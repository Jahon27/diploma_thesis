class PickupKiosk:
    def __init__(self, kioskId: str, location: str):
        self._kioskId = kioskId
        self._location = location
        self._lastStatus = ""
        self._service: 'PickupService' = None  # association to PickupService

    def submitCode(self, code: str) -> None:
        """
        Triggers the parcel collection process.
        According to the sequence diagram, this leads to a call to
        service.collectParcel(code). The validity of the code is evaluated
        inside the service (see PickupService.collectParcel).
        """
        if self._service is None:
            raise RuntimeError("PickupService not associated with this kiosk.")
        # The sequence diagram shows the collectParcel call originating from the kiosk.
        result = self._service.collectParcel(code)
        # The return value (e.g., "pickupAccepted" or "pickupDenied") could be used
        # to update the kiosk's status, but the class diagram does not specify
        # a return value for submitCode. We store it in lastStatus for illustration.
        self._lastStatus = result


class PickupService:
    def __init__(self, serviceId: str):
        self._serviceId = serviceId
        self._pickupCode = ""
        self._attemptCount = 0
        self._log: 'PickupLog' = None        # association to PickupLog
        self._locker: 'ParcelLocker' = None  # association to ParcelLocker

    def collectParcel(self, code: str) -> str:
        """
        Processes a parcel pickup attempt.
        The sequence diagram shows an ALT fragment based on [codeValid] / [codeInvalid].
        Since the validity condition is not detailed in the class diagram,
        we use a placeholder. In a real implementation, this would be replaced
        with actual validation logic (e.g., checking against a stored code).
        """
        self._pickupCode = code
        self._attemptCount += 1

        # ALT fragment: [codeValid] / [codeInvalid]
        # The condition below is a placeholder; replace with real validation.
        if False:  # placeholder for [codeValid]
            # Valid code path
            if self._locker is not None:
                self._locker.unlock()
            if self._log is not None:
                self._log.recordSuccess()
            return "pickupAccepted"
        else:
            # Invalid code path
            if self._log is not None:
                self._log.recordDenial()
            return "pickupDenied"


class PickupLog:
    def __init__(self, logId: str):
        self._logId = logId
        self._lastOutcome = ""
        self._eventCount = 0

    def recordSuccess(self) -> None:
        self._lastOutcome = "Success"
        self._eventCount += 1

    def recordDenial(self) -> None:
        self._lastOutcome = "Denial"
        self._eventCount += 1


class ParcelLocker:
    def __init__(self, lockerId: str, parcelId: str):
        self._lockerId = lockerId
        self._parcelId = parcelId
        self._doorOpen = False

    def unlock(self) -> None:
        self._doorOpen = True