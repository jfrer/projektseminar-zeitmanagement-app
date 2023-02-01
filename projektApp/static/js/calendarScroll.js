//aktuelles Datum in Tag, Monat und Jahr splitten
var currentTime = new Date();
var year = currentTime.getFullYear();
var month = currentTime.getMonth()+1; //Zero based
var day = currentTime.getDate();
//Monat und Jahr aus URL
const url = document.URL;
const urlSplit = url.split("/");
const docMonth = parseInt(urlSplit[urlSplit.length -1], 10);
const docYear = parseInt(urlSplit[urlSplit.length -2], 10);
console.log(year, month, day)
//falls kein Element in loop gefunden
var flag = false;

//nur für aktuellen Monat
if (year == docYear && month == docMonth){
    //Erstes Element finden ab heute, wenn keins mehr ab heute, dann bis Ende des Monats scrollen
    const daysInMonth = new Date(year, month, 0).getDate();
    for (let i= day; i <= daysInMonth; i++){
        if(i < 10){
            dayDiv = document.getElementById('tag-0'+i) //Prefix für Tage von 01 bis 09
        }
        else {
            dayDiv = document.getElementById('tag-'+i)
        }
        if(dayDiv){
            dayDiv.scrollIntoView()
            flag = true;
            break;
        }
    }
    //wenn es nach heute keinen Tag mit Terminen mehr im Monat gibt, scroll bis zum Ende
    if (!flag) {
        container = document.getElementById("scrollCalendar");
        if (container) {
            container.scroll({ top: container.scrollHeight, behavior: 'smooth' });
            console.log("Erfolg")
        }
    }
}