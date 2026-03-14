
from flask import Flask,request,jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime ,timezone

app = Flask(__name__) 

app.config["SQLALCHEMY_DATABASE_URI"]="mysql+pymysql://root:1712@localhost/category_db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False     

db =SQLAlchemy(app)

class Category(db.Model):
    id = db.Column(db.Integer,primary_key= True,autoincrement=True)
    title = db.Column(db.String(50),nullable=False)
    subtitle = db.Column(db.String(80),nullable=False)
    description = db.Column(db.String(200),nullable= False)
    image = db.Column(db.String(100))
    status = db.Column(db.Boolean,default = True)
    delete_status=db.Column(db.Boolean,default = False)
    create_at= db.Column(db.DateTime,default=lambda:datetime.now(timezone.utc)) 
    update_at = db.Column(db.DateTime,onupdate=lambda:datetime.now(timezone.utc))
    delete_at = db.Column(db.DateTime) 
    def  to_dict(self):
         return{
             "id":self.id,
             "title":self.title,
             "subtitle":self.subtitle,
             "description":self.description,
             "image":self.image,
             "status":self.status,
             "delete_status":self.delete_status,
             "create_at":self.create_at,
             "update_at":self.update_at,
             "delete_at":self.delete_at 
         }
with app.app_context():
    db.create_all() 

@app.route("/create",methods=["POST"])
def create_category():
    data = request.json

    for item in data:
        new_category=Category(
               title = item["title"],
               subtitle = item["subtitle"],
               description = item["description"],
               image = item["image"],
               status = item["status"],
               delete_status = item["delete_status"]
        )
        db.session.add(new_category)
    db.session.commit()
    return jsonify({"message":"category created"})
#---------------fetch all category-------------------------
@app.route("/fetch_all",methods=["GET"])
def get_categories():
    categories = Category.query.filter_by(delete_status=False).all()
    result=[] 
    if not categories:
        return jsonify({"message":"category not found"})
    for c in categories:
        result.append({
               "id":c.id,
               "title":c.title,
               "subtitle":c.subtitle,
               "description":c.description,
               "image":c.image,
               "status":c.status,
               "delete_status":c.delete_status
        })
    return jsonify(result) 
#---------------fetch category by id-----------------
@app.route("/fetch_by_id/<int:id>",methods=["GET"])

def get_category(id):
    category = Category.query.get(id)

    if not category:
        return jsonify({"message":"category not found"})
    return jsonify({
        "id":category.id,
        "title":category.title,
        "subtitle":category.subtitle,
        "description":category.description,
        "image":category.image,
        "status":category.status,
        "delete_status":category.delete_status
    }) 
#------------------update category---------------------- 
@app.route("/update/<int:id>",methods=["PUT"]) 

def update_category(id):
    category = Category.query.get(id) 

    data = request.json 

    category.title = data["title"]
    category.subtitle = data["subtitle"]
    category.description = data["description"]
    category.image = data["image"]
    category.status=data["status"]
    category.delete_status = data["delete_status"] 

    db.session.commit()

    return jsonify({"message":"category updated"}) 

#----------delete category--------------
@app.route("/delete/<int:id>",methods=["PUT"])

def delete_category(id):
    category = Category.query.get(id) 

    category.delete_status = True 
    category.delete_at = datetime.now(timezone.utc)

    db.session.commit()

    return jsonify({"message":"category deleted"}) 


if __name__ =="__main__":
    app.run(debug=True)



