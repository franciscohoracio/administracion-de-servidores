IMAGE ?= miapp:latest
NAME  ?= miapp
PORT  ?= 8080

.PHONY: build run stop push clean

build:
	docker build -t $(IMAGE) .

run: build
	docker run -d --rm -p $(PORT):80 --name $(NAME) $(IMAGE)

stop:
	-docker stop $(NAME)

push:
	docker push $(IMAGE)

clean: stop
	-docker rmi $(IMAGE)
