from parsel import Selector
import re
import json
from db import *

def parse_lulu(content):
    html_data = Selector(body=content)
    address = html_data.xpath("//div[contains(@class,'row promoTag')]")

    # print(address)
    data_list = []
    for product in address:

        img = product.xpath("//a[@class='zoom-viewer-link']//img/@src").get()
        name = product.xpath("normalize-space(.//h1)").get()
        prise = product.xpath("//span[@class='markdown-prices']//span[@aria-hidden='true']/text()").get()
        us_size = product.xpath("//span[@class='size-btns']//label[contains(@for,'US')]/text()").getall()
        uk_size = product.xpath("//span[@class='size-btns']//label[contains(@for,'UK')]/text()").getall()
        
        data_list.append({
            "image":img,
            "name" : name,
            "prise" : prise,
            "us_size" : us_size,
            "uk_size" : uk_size
        })
        
        insert_lulu(data_list[0])
        with  open("lulu_output.json","w",encoding="utf-8") as f:
                    json.dump(data_list,f,ensure_ascii=False,indent=4)


def parse_bonker(content):
    html_data = Selector(body=content)

    scripts = html_data.xpath("//script/text()").getall()

    for script in scripts:

        if "window.hulkappsWishlist.productJSON" in script:

            # Extract JSON part
            match = re.search(
                r'window\.hulkappsWishlist\.productJSON\s*=\s*(\{.*?\});',
                script,
                re.DOTALL
            )
            product_data=[]
            if match:

                json_text = match.group(1)

                # Convert string to json
                data = json.loads(json_text)

                variants = []
                for each_variants in data.get("variants"):
                    variants.append({
                        "variant_id" :each_variants.get("id"),
                        "title" : each_variants.get("title"),
                        "sku" : each_variants.get('sku'),
                        "name" : each_variants.get("name"),
                        "price" : each_variants.get('price')
                    })

                product_data.append({
                    "title" :data.get("title"),
                    "description" : data.get("description"),
                    "vendor" : data.get("vendor"),
                    "price_min" : data.get('price_min')/100,
                    "price_max" : data.get("compare_at_price_min")/100,
                    "images" : data.get("images"),
                    "content" : data.get("content"),
                    "variants" : variants

                })

                insert_bonker(product_data[0])
                with  open("bonker_output.json","w",encoding="utf-8") as f:
                    json.dump(product_data,f,ensure_ascii=False,indent=4)


def parse_only(content):
    html_data = Selector(body=content)
    product_data =[]

    script = html_data.xpath('string(//script[contains(text(),"ProductGroup")]/text())').get()
    script = json.loads(script).get("hasVariant")[0]
    # with open("only_output.json","w",encoding="utf-8") as f:
    #     json.dump(product_data,f,ensure_ascii=False,indent=4)

    product_data.append({
                    "title" :script.get("name"),
                    "images" : script.get("images") if script.get("images") else script.get("image"),
                    "sku" : script.get("sku"),
                    "url" :script.get("offers").get("url"),
                    "price" :script.get("offers").get("price")
                })
    
    insert_only(product_data[0])

    with open("only_output.json","w",encoding="utf-8") as f:
                    json.dump(product_data,f,ensure_ascii=False,indent=4)
