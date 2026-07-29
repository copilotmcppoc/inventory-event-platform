from dataclasses import dataclass, field
from typing import Literal
@dataclass(frozen=True)
class Event: aggregate_id:str; sequence:int; kind:str; quantity:int
@dataclass
class Stock:
 sku:str; on_hand:int=0; reserved:int=0; version:int=0
 def apply(self,e:Event):
  if e.sequence != self.version+1: raise ValueError('sequence gap')
  if e.kind=='RECEIVED': self.on_hand += e.quantity
  elif e.kind=='RESERVED': self.reserved += e.quantity
  elif e.kind=='RELEASED': self.reserved -= e.quantity
  elif e.kind=='SHIPPED': self.on_hand -= e.quantity; self.reserved -= e.quantity
  else: raise ValueError('unknown event')
  if self.on_hand < 0 or self.reserved < 0 or self.reserved > self.on_hand: raise ValueError('invalid stock invariant')
  self.version=e.sequence
 @property
 def available(self): return self.on_hand-self.reserved
