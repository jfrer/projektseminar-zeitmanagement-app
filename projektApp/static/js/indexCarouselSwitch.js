//für Terminüberblick
        //bei Wechsel der Slide soll der aktive Button wechseln (Event: slide.bs.carousel)
        const dayCarousel = document.getElementById('daySelection');
        dayCarousel.addEventListener('slide.bs.carousel', event => {
            //event.from ist der Index der vorherigen Slide und event.to der der nächsten
            prevItem = dayCarousel.querySelector('#selectionButtons').children[event.from];
            nextItem = dayCarousel.querySelector('#selectionButtons').children[event.to];
            prevItem.classList.remove("active");
            nextItem.classList.add("active");
        });