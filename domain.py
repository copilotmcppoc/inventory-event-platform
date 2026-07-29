from .domain import Stock,Event
class InventoryService:
 def __init__(self,store): self.store=store
 async def load(self,sku):
  stock=Stock(sku)
  for e in await self.store.read(sku): stock.apply(e)
  return stock
 async def reserve(self,sku,qty,expected_version):
  if qty<=0: raise ValueError('quantity must be positive')
  stock=await self.load(sku)
  if stock.version!=expected_version: raise RuntimeError('optimistic concurrency conflict')
  if stock.available<qty: raise ValueError('insufficient available stock')
  e=Event(sku,stock.version+1,'RESERVED',qty); await self.store.append(e,expected_version); return e
