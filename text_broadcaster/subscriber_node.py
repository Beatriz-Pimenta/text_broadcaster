# this is the subscriber node
# it will subscribe to the /tts_input topic, log received messages and store them in received_messages.txt (with a timestamp)



import rclpy # imports the ROS 2 Python client library
from rclpy.node import Node # imports the base class used to create ROS 2 nodes
from std_msgs.msg import String # imports the String message type, which is used to send simple text messages
from datetime import datetime # this will be used to put a timestamp on the messages that the subscriber receives


# defines a class TextPublisher that inherits from Node, making it a ROS 2 node:

class TextSubscriber(Node):
	def __init__(self):
		super().__init__('subscriber_node') # inicializes the base class with the noe name 'subscriber_node'
		
		# this will create a subscriber:
		self.subscription = self.create_subscription(
			String, # message type
			'/tts_input', # topic to which it will be subscribed
			self.listener_callback, # when a message is received, it calls self.listener_callback
			10 # queue size for buffering incoming messages
		)

		self.get_logger().info('TextSubscriber node has started.')
	
	def listener_callback(self, msg):
		time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
		text = f'[{time}] I heard: "{msg.data}"' # creates a formatted string with the current timestamp and the message's content
		self.get_logger().info(text) # logs the received message to the terminal
		
		# this will open (or create) a file named received_messages.txt in append mode:
		with open('received_messages.txt', 'a') as f:
			f.write(text + '\n') # writes the log into the file and then adds a new line
		
def main(args=None):
	rclpy.init(args=args) # initializes the ROS 2 client library
	node = TextSubscriber() # creates an instance of the TextPublisher node

	try:
		rclpy.spin(node) # starts processing callbacks and keeps the node alive
	except KeyboardInterrupt:
		node.get_logger().info('Keyboard interrupt received. Shutting down...')
	finally:
		node.destroy_node() # destroys the node
		rclpy.shutdown() # shuts down
	
if __name__ == '__main__':
	main()
