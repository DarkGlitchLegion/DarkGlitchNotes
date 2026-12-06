from pymemcache.client.base import Client

client = Client('10.0.1.1:11211')
client.set('key', '0 900 5')
print(client.get('key'))
