const semicircle = document.querySelectorAll('.semicircle ');
var minutes;
var reload;
var timerLoop;//kreis
let time;// in sekunden
let startstop= document.getElementById('btn');
let run= false;
let runTime= "25min";
let start="Start";
let workload=0;
let id= document.getElementById('veranstaltungs_id').value;


// POST Request mit id des Ausgewählten Moduls und der bearbeiteten Zeit
function post_Request(){
    id= document.getElementById('veranstaltungs_id').value;
    $.post(window.location.href,{
      id: id,
      zeit: workload
    });
   }
   // StartStop Button 
startstop.addEventListener("click", function(){

  
   document.getElementById('veranstaltungs_id').disabled=false;
   const countdown = document.getElementById('timer');
   if(!run) {
      if (runTime === "25min") {
         time = 24*60+59;
       } else {
         time = 5*60;
       }
      
      reload = setInterval(update, 1000);
      kreis(time);
      // Update Funktion stellt den Timer dar
   function update(){
      minutes= Math.floor(time/60);
      let seconds = time%60;
      seconds = seconds <10 ? '0' + seconds : seconds;
      countdown.innerHTML= `${minutes}: ${seconds}`;
      time--;
   
      if(time === 0) {
         if (runTime === "25min") {
           runTime = "5min";
           time = 5*60;
           clearInterval(timerLoop);
           kreis(time);
           workload=25;
           post_Request();
          
           
           
         } else {
           runTime = "25min";
           time = 25*60;
           clearInterval(timerLoop);
           kreis(time);
         }
      }

   }
   run = true;
   startstop.innerHTML = "Stop";
   document.getElementById('veranstaltungs_id').disabled=true;
}else{
   if(runTime==="5min"){
      workload=0;
   }
   else{
      workload= (25-minutes);
   }
   
   post_Request();
   clearInterval(reload);
   clearInterval(timerLoop);
   run = false;
   startstop.innerHTML = "Start";
   
}
   
})



// Kreisfunktion stellt den ablaufenden Kreis dar
function kreis(time){
   const hr = 0;
   const min=0;
   const sec=time;

   const hours = hr*3600000;
   const minutes = min*60000;
   const seconds = sec*1000;
   const setTime = hours+minutes+seconds;
   const start=Date.now();
   const futureTime= start+ setTime;

   document.querySelector('.startcircle').style.display='none';
   
   timerLoop= setInterval(countDownTimer);
   
   

   function countDownTimer(){
      //const timerLoop = setInterval(countDownTimer);
      const currentTime= Date.now();
      const remainingTime= futureTime-currentTime;
      const angle = (remainingTime/setTime)*360;

      if(angle>180){
         semicircle[2].style.display= 'none';
         semicircle[0].style.transform= 'rotate(180deg)';
         semicircle[1].style.transform= `rotate(${angle}deg)`;
      } else{
         semicircle[2].style.display= 'block';
         semicircle[0].style.transform= `rotate(${angle}deg)`;
         semicircle[1].style.transform= `rotate(${angle}deg)`;
      }
      if(remainingTime<0){
         
         clearInterval(timerLoop);
         
         }
   }
   
}