class PrintSpooler:
    def __init__(self, spoolerId: str = "", activeBatchId: str = ""):
        self.spoolerId: str = spoolerId
        self.activeBatchId: str = activeBatchId
        self.printedCount: int = 0
        self.deferredCount: int = 0

    def processBatch(self) -> None:
        # Loop while there are queued jobs (as indicated by the loop guard [queuedJob])
        while self.queue.hasJobs():
            job: PrintJob = self.queue.dequeue()
            # Check printer availability
            if self.printer.canPrint(job):
                # Printer ready branch
                self.printer.printDocument(job)
                job.markPrinted()
                self.log.recordPrinted(job)
                self.updateCounters(True)
            else:
                # Printer unavailable branch
                job.markDeferred()
                self.log.recordDeferred(job)
                self.updateCounters(False)

    def updateCounters(self, printed: bool) -> None:
        if printed:
            self.printedCount += 1
        else:
            self.deferredCount += 1


class PrintQueue:
    def __init__(self, queueId: str = "", capacity: int = 0):
        self.queueId: str = queueId
        self.jobCount: int = 0
        self.capacity: int = capacity
        self.paused: bool = False
        self._jobs: list = []  # internal storage for jobs

    def hasJobs(self) -> bool:
        return self.jobCount > 0 and not self.paused

    def dequeue(self) -> 'PrintJob':
        if self._jobs:
            self.jobCount -= 1
            return self._jobs.pop(0)
        raise RuntimeError("No jobs available in queue")


class PrintJob:
    def __init__(self, jobId: str = "", documentName: str = "", pageCount: int = 0):
        self.jobId: str = jobId
        self.documentName: str = documentName
        self.pageCount: int = pageCount
        self.status: str = "pending"

    def markPrinted(self) -> None:
        self.status = "printed"

    def markDeferred(self) -> None:
        self.status = "deferred"


class OfficePrinter:
    def __init__(self, printerId: str = "", online: bool = True, paperSheets: int = 0, tonerPercent: int = 0):
        self.printerId: str = printerId
        self.online: bool = online
        self.paperSheets: int = paperSheets
        self.tonerPercent: int = tonerPercent

    def canPrint(self, job: PrintJob) -> bool:
        # Simplified availability check
        return self.online and self.paperSheets >= job.pageCount and self.tonerPercent > 0

    def printDocument(self, job: PrintJob) -> None:
        if self.canPrint(job):
            self.paperSheets -= job.pageCount
            # Simulate printing; actual printing logic would go here
        else:
            raise RuntimeError("Printer cannot print the job")


class PrintLog:
    def __init__(self, logId: str = ""):
        self.logId: str = logId
        self.printedEntries: int = 0
        self.deferredEntries: int = 0
        self.lastJobId: str = ""

    def recordPrinted(self, job: PrintJob) -> None:
        self.printedEntries += 1
        self.lastJobId = job.jobId

    def recordDeferred(self, job: PrintJob) -> None:
        self.deferredEntries += 1
        self.lastJobId = job.jobId