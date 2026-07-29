class AvailabilityProjection:
 def __init__(self): self.rows={}
 def handle(self,event):
  row=self.rows.setdefault(event.aggregate_id,{'on_hand':0,'reserved':0,'last_sequence':0})
  if event.sequence<=row['last_sequence']: return False
  if event.kind=='RECEIVED': row['on_hand']+=event.quantity
  elif event.kind=='RESERVED': row['reserved']+=event.quantity
  elif event.kind=='RELEASED': row['reserved']-=event.quantity
  elif event.kind=='SHIPPED': row['on_hand']-=event.quantity; row['reserved']-=event.quantity
  row['last_sequence']=event.sequence; return True
