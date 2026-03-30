import tornado.web
import tornado.ioloop

class HelloHandler(tornado.web.RequestHandler):
    def get(self):
        self.write("Hello World")

app = tornado.web.Application([(r"/", HelloHandler)])

if __name__ == "__main__":
    app.listen(8000)
    tornado.ioloop.IOLoop.current().start()
