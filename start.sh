#!/bin/bash

docker compose up -d --build
docker compose exec web python manage.py mkmodel p r 10x6
docker compose exec web python manage.py mkmodel p r 12x5  
docker compose exec web python manage.py mkmodel p r 15x4  
docker compose exec web python manage.py mkmodel p r 20x3  
docker compose exec web python manage.py mkmodel p s 8x8   
docker compose exec web python manage.py mkmodel s r 5x4x3 
docker compose exec web python manage.py mkmodel s r 6x5x2 
docker compose exec web python manage.py mkmodel s r 10x3x2
docker compose exec web python manage.py mkmodel s s 5x5x4 
docker compose exec web python manage.py mkmodel s s 4x4x6 
docker compose exec web python manage.py mkmodel s s 3x3x10
docker compose exec web python manage.py mkmodel s t 4x4x5 
docker compose exec web python manage.py mkmodel s t 5x3x5
docker compose exec web python manage.py mkmodel s t 6x6x3 
docker compose exec web python manage.py mkmodel s t 7x5x3 
docker compose exec web python manage.py mkmodel s t 8x4x3 
docker compose exec web python manage.py mkmodel s t 9x3x3 
docker compose exec web python manage.py collectstatic --noinput
