import globalPluginHandler
from logHandler import log
import braille
from brailleDisplayDrivers.lib.CadenceDisplayDriverWithImage import CadenceDisplayDriverWithImage
from brailleDisplayDrivers.lib.CadenceDisplayDriverWithTable import CadenceDisplayDriverWithTable
from brailleDisplayDrivers.lib.MainCadenceDisplayDriver import is_currently_retrying
import wx

log.info("CadencePlugin Init")

# taken keys: NVDA + inrq81[]m7spu5243adflbtc6k
# remaining keys: NVDA + eghjovwxyz

RESTORE_DELAY_MS = 10

class GlobalPlugin(globalPluginHandler.GlobalPlugin):
	def __init__(self):
		super().__init__()
		self.restoreTimer = None

	def terminate(self):
		if self.restoreTimer and self.restoreTimer.IsRunning():
			self.restoreTimer.Stop()
		super().terminate()
	
	def script_doToggleImage(self, gesture):
		"""Toggle image mode (Cadence)"""
		display = braille.handler.display
		if isinstance(display, CadenceDisplayDriverWithImage):
			display.doToggleImage()			
		else:
			log.error("doToggleImage without CadenceDisplayDriver")

	def script_doToggleTable(self, gesture):
		"""Toggle table mode (Cadence)"""
		display = braille.handler.display
		if isinstance(display, CadenceDisplayDriverWithTable):
			display.doToggleTable()
		else:
			log.error("doToggleTable without CadenceDisplayDriver")	

	def script_cycleCadenceLayout(self, gesture):
		"""Cycle Cadence duet layout (wide / tall / other valid forms)"""
		display = braille.handler.display
		if isinstance(display, CadenceDisplayDriverWithImage):
			try:
				display.cycleDevPositions()
			except Exception as e:
				log.error(f"cycleCadenceLayout failed: {e}")
		else:
			log.error("cycleCadenceLayout without CadenceDisplayDriver")
	
	def restoreConnection(self):
		self.restoreTimer = None
		if not braille.handler.setDisplayByName("CadenceDisplayDriver"):
			log.error("Failed to reconnect to cadence device")

	def script_doReconnect(self, gesture):
		"""Attempt to reconnect to cadence device"""
		if self.restoreTimer and self.restoreTimer.IsRunning():
			self.restoreTimer.Stop()

		if not braille.handler.setDisplayByName("noBraille"):
			log.error("Failed to switch to no braille")

		self.restoreTimer = wx.CallLater(RESTORE_DELAY_MS, self.restoreConnection)


	# taken shortcuts: 1qrnm7s23pu54adflbtc6kg
	__gestures={
		"kb:NVDA+I": "doToggleImage",
		"br(hidBrailleStandard):space+dot2+dot4": "doToggleImage",
		"kb:NVDA+shift+I": "cycleCadenceLayout",
		"kb:NVDA+Shift+T": "doToggleTable",
		"br(hidBrailleStandard):space+dot1+dot2+dot4+dot5": "doToggleTable",
		"kb:NVDA+Shift+C": "doReconnect",
	}
