from eapp.models import Category, Product

def load_categories():
    return Category.query.order_by('id').all()


def load_products():
    query = Product.query

  #  if kw:
      #  query = query.filter(Product.name.contains(kw))

    #if cate_id:
       # query = query.filter(Product.cate)

    return query.order_by('id').all()