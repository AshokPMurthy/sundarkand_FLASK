// Please see documentation at https://learn.microsoft.com/aspnet/core/client-side/bundling-and-minification
// for details on configuring this project to bundle and minify static web assets.

// Write your JavaScript code.
$(document).ready(function(){

    // Initialize "top sale" owl carousel
    $("#top-sale .owl-carousel").owlCarousel({
        loop: false,  // prevents the carousel from duplicating items
        nav: true,
        dots: true,
        responsive: {
            0: {
                items: 1
            },
            600: {
                items: 3
            },
            1000: {
                items: 4
            }
        }
    });

    // When the class="open-exampleModaDialog" is clicked in "index.cshtml"
    $(document).on("click", ".open-exampleModaDialog", function () {

        var awadhi = $(this).data("awadhi");
        var english = $(this).data("english");
        var imageurl = $(this).data("imageurl");
        var title = $(this).data("title");

        //alert("modaltitle = " + modaltitle);
        // change "card-header" text of modal to "title"
        $("#title").text(title);
        $("#awadhi").html("<u>Hindi:</u> " + awadhi);
        $("#english").html("<u>English:</u> " + english);
        $("#image").attr("src", imageurl);
        
    });

});
