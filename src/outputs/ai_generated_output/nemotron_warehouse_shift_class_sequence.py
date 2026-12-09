import datetime
from typing import List

class WarehouseCoordinator:
    def __init__(self, shiftId: str, warehouseId: str,
                 receiving: 'ReceivingQueue',
                 inspection: 'GoodsInspector',
                 inventory: 'StockInventory',
                 dispatch: 'DispatchQueue',
                 carrier: 'CarrierGateway',
                 audit: 'WarehouseAuditLog'):
        self._shiftId: str = shiftId
        self._warehouseId: str = warehouseId
        self._receivedCount: int = 0
        self._shippedCount: int = 0
        self._exceptionCount: int = 0
        self.receiving: ReceivingQueue = receiving
        self.inspection: GoodsInspector = inspection
        self.inventory: StockInventory = inventory
        self.dispatch: DispatchQueue = dispatch
        self.carrier: CarrierGateway = carrier
        self.audit: WarehouseAuditLog = audit

    def runShift(self) -> None:
        self.processReceipts()
        self.processDispatches()

    def processReceipts(self) -> None:
        # loop over receipts
        while self.receiving.hasReceipts():
            receiptId: str = self.receiving.nextReceipt()
            inspectionPassed: bool = self.inspection.inspectReceipt(receiptId)
            if inspectionPassed:  # alt branch: inspection passed
                self.inventory.receiveStock(receiptId)
                self.audit.recordReceipt(receiptId)
                self._receivedCount += 1
            else:  # alt branch: inspection failed
                self.inspection.recordDefect(receiptId)
                self.audit.recordRejection(receiptId)
                self._exceptionCount += 1

    def processDispatches(self) -> None:
        # loop over orders
        while self.dispatch.hasOrders():
            orderId: str = self.dispatch.nextOrder()
            stockReserved: bool = self.inventory.reserveStock(orderId)
            if stockReserved:  # alt branch: stock reserved
                trackingId: str = self.carrier.bookShipment(orderId)
                self.inventory.commitShipment(orderId)
                self.audit.recordShipment(trackingId)
                self._shippedCount += 1
            else:  # alt branch: stock unavailable
                self.audit.recordBackorder(orderId)

    def resetCounters(self) -> None:
        self._receivedCount = 0
        self._shippedCount = 0
        self._exceptionCount = 0

class ReceivingQueue:
    def __init__(self, queueId: str, capacity: int, dockCode: str):
        self._queueId: str = queueId
        self._pendingReceiptIds: List[str] = []
        self._nextIndex: int = 0
        self._capacity: int = capacity
        self._dockCode: str = dockCode

    def hasReceipts(self) -> bool:
        return self._nextIndex < len(self._pendingReceiptIds)

    def nextReceipt(self) -> str:
        if self.hasReceipts():
            receiptId = self._pendingReceiptIds[self._nextIndex]
            self._nextIndex += 1
            return receiptId
        raise IndexError("No receipts available")

    def enqueueReceipt(self, receiptId: str) -> None:
        self._pendingReceiptIds.append(receiptId)

    def size(self) -> int:
        return len(self._pendingReceiptIds) - self._nextIndex

class GoodsInspector:
    def __init__(self, inspectorId: str, stationCode: str):
        self._inspectorId: str = inspectorId
        self._stationCode: str = stationCode
        self._checkedCount: int = 0
        self._failedCount: int = 0
        self._lastReceiptId: str = ""

    def inspectReceipt(self, receiptId: str) -> bool:
        self._checkedCount += 1
        self._lastReceiptId = receiptId
        # Simple deterministic rule: fail if receiptId ends with 'F'
        return not receiptId.endswith('F')

    def recordDefect(self, receiptId: str) -> None:
        self._failedCount += 1
        self._lastReceiptId = receiptId

    def getFailedCount(self) -> int:
        return self._failedCount

    def resetCounters(self) -> None:
        self._checkedCount = 0
        self._failedCount = 0
        self._lastReceiptId = ""

class StockInventory:
    def __init__(self, inventoryId: str, warehouseCode: str):
        self._inventoryId: str = inventoryId
        self._warehouseCode: str = warehouseCode
        self._availableUnits: int = 0
        self._reservedUnits: int = 0
        self._lastMovementId: str = ""

    def receiveStock(self, receiptId: str) -> None:
        self._availableUnits += 1
        self._lastMovementId = receiptId

    def reserveStock(self, orderId: str) -> bool:
        if self._availableUnits > 0:
            self._availableUnits -= 1
            self._reservedUnits += 1
            self._lastMovementId = orderId
            return True
        return False

    def commitShipment(self, orderId: str) -> None:
        if self._reservedUnits > 0:
            self._reservedUnits -= 1
            self._lastMovementId = orderId

    def releaseStock(self, orderId: str) -> None:
        if self._reservedUnits > 0:
            self._reservedUnits -= 1
            self._availableUnits += 1
            self._lastMovementId = orderId

    def resetCounters(self) -> None:
        # No counters to reset in this class per diagram
        pass

class DispatchQueue:
    def __init__(self, queueId: str, priorityOrderCount: int, cutoffTime: datetime.datetime):
        self._queueId: str = queueId
        self._pendingOrderIds: List[str] = []
        self._nextIndex: int = 0
        self._priorityOrderCount: int = priorityOrderCount
        self._cutoffTime: datetime.datetime = cutoffTime

    def hasOrders(self) -> bool:
        return self._nextIndex < len(self._pendingOrderIds)

    def nextOrder(self) -> str:
        if self.hasOrders():
            orderId = self._pendingOrderIds[self._nextIndex]
            self._nextIndex += 1
            return orderId
        raise IndexError("No orders available")

    def enqueueOrder(self, orderId: str) -> None:
        self._pendingOrderIds.append(orderId)

    def size(self) -> int:
        return len(self._pendingOrderIds) - self._nextIndex

class CarrierGateway:
    def __init__(self, gatewayId: str, carrierCode: str, pickupWindow: str):
        self._gatewayId: str = gatewayId
        self._carrierCode: str = carrierCode
        self._pickupWindow: str = pickupWindow
        self._bookedCount: int = 0
        self._lastTrackingId: str = ""

    def bookShipment(self, orderId: str) -> str:
        self._bookedCount += 1
        trackingId = f"TRK-{orderId}-{self._bookedCount}"
        self._lastTrackingId = trackingId
        return trackingId

    def cancelShipment(self, trackingId: str) -> None:
        if self._bookedCount > 0:
            self._bookedCount -= 1
        self._lastTrackingId = trackingId

    def getShipmentStatus(self, trackingId: str) -> str:
        if trackingId.startswith("TRK"):
            return "SHIPPED"
        return "UNKNOWN"

    def isAvailable(self) -> bool:
        # Simplified: always available
        return True

    def resetCounters(self) -> None:
        self._bookedCount = 0
        self._lastTrackingId = ""

class WarehouseAuditLog:
    def __init__(self, logId: str, destination: str):
        self._logId: str = logId
        self._destination: str = destination
        self._eventCount: int = 0
        self._lastEventType: str = ""
        self._lastEntityId: str = ""

    def recordReceipt(self, receiptId: str) -> None:
        self._eventCount += 1
        self._lastEventType = "receipt"
        self._lastEntityId = receiptId

    def recordRejection(self, receiptId: str) -> None:
        self._eventCount += 1
        self._lastEventType = "rejection"
        self._lastEntityId = receiptId

    def recordShipment(self, trackingId: str) -> None:
        self._eventCount += 1
        self._lastEventType = "shipment"
        self._lastEntityId = trackingId

    def recordBackorder(self, orderId: str) -> None:
        self._eventCount += 1
        self._lastEventType = "backorder"
        self._lastEntityId = orderId

    def resetCounters(self) -> None:
        self._eventCount = 0
        self._lastEventType = ""
        self._lastEntityId = ""