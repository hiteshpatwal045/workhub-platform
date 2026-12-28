import asyncio

async def hello():
  print("Hello started")
  await asyncio.sleep(5)
  print("Hello Finished")

async def hold():
  print("Hold Started")
  await asyncio.sleep(2)
  print("Hold Finished")

async def main():
  await asyncio.gather(
    hello(),
    hold()
  )
asyncio.run(main())


async def drink():
  print("I am drinking water")

asyncio.run(drink())