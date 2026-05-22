from curl_cffi import requests
from parsel import Selector
import json
from lxml import html

DEFAULT_HEADERS = {
    "User-Agent":"Mozila/5.0"
}

lulu_url = "https://www.lululemon.com.hk/en-in/p/metal-vent-tech-short-sleeve-shirt/prod11710026.html?dwvar_prod11710026_color=074072"
only_url = "https://www.only.in/products/902478501-dark-brown-striped-cropped-knit-top"
bonker_url = "https://www.bonkerscorner.com/collections/baby-doll/products/hibiscus-haze-beaded-embroidery-baby-tee-1"

