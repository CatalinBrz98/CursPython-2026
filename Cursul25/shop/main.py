from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from routers import shop_router, users_router

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to my online shop!"}

@app.get("/ceva", response_class=HTMLResponse)
def ceva():
    return """<html>
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width">
    <title>Exercitiul 3</title>
    <script>
      window.onload=function(){
        var d=document.createElement("div");
        var timp=new Date();
        var ore=timp.getHours();
        var min=timp.getMinutes();
        var sec=timp.getSeconds();
        if (ore<10)
          var ora="0"+ore;
        else
          var ora=ore;
        if (min<10)
          var minute="0"+min;
        else
          var minute=min;
        if (sec<10)
          var secunde="0"+sec;
        else
          var secunde=sec;
        d.innerHTML="Florea Maria-Alexandra, accesat la: "+ora+":"+minute+":"+secunde;
        document.body.appendChild(d);
        var butoane=document.getElementsByTagName("input");
        var i=0;
        var t=setInterval(function(){
          d.className=butoane[i].className;
          butoane[i].click();
          i=i+1;
          if (i==5)
            i=0;
        },3000);
        window.onkeydown=function(event)
        {
        	if(event.key>="0" && event.key<="9")
        	{
        		localStorage.setItem("selectedButton",i);
        		i=6;
        	}
        }
    }

    </script>
  </head>
  <body>
  <input type="radio" name="button" class="a"><label for="a">a</label><br>
  <input type="radio" name="button" class="b"><label for="b">b</label><br>
  <input type="radio" name="button" class="c"><label for="c">c</label><br>
  <input type="radio" name="button" class="d"><label for="d">d</label><br>
  <input type="radio" name="button" class="e"><label for="e">e</label><p>&nbsp;</p>
  </body>
</html>
"""

app.include_router(users_router)
app.include_router(shop_router)
