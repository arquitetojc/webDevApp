/*
 * Student Name: Jose-Claudio Oliveira Jr
 * Student ID: 041 008 759
 * Course: CST8209 - Web Programming I
 * Semester: Fall 2026
 * Assignment: 3 (Calendar of Events - Part 3)
 * Date Submitted: 26 Nov 2026
 */

// Global array to store all events
var events = []; 

$(document).ready(function () {

    // Form elements
    const form = $("#eventForm");
    const title = $("#eventTitle");
    const date = $("#dateInput");
    const description = $("#EventDescription");

    // Feedback messages
    title.after('<small id="titleMsg" class="field-message"></small>');
    date.after('<small id="dateMsg" class="field-message"></small>');
    description.after('<small id="descriptionMsg" class="field-message"></small>');

    $("#removeEventButton").after('<small id="formMsg"></small>');

    // Hide feedback messages initially
    $(".field-message").hide();

    // --------------------------------
    //      VALIDATION FUNCTIONS
    // --------------------------------

    function validateTitle() {

        let value = title.val().trim();

        if (value === "") {
            $("#titleMsg")
                .text("⚠️ Event title is required.")
                .css("color", "red")
                .show();
            return false;
        }

        if (value.length < 3) {
            $("#titleMsg")
                .text("⚠️ Title must contain at least 3 characters.")
                .css("color", "red")
                .show();
            return false;
        }

        $("#titleMsg")
            .text("✅ Valid event title!")
            .css("color", "green")
            .show();
        return true;
    }

    function validateDate() {
        let value = date.val();

        if (value === "") {
            $("#dateMsg")
                .text("⚠️ Please select an event date.")
                .css("color", "red")
                .show();
            return false;
        }

        // Check that the date is a valid calendar date
        let selectedDate = new Date(value + "T00:00:00");

        if (isNaN(selectedDate.getTime()) ||
            selectedDate.toISOString().slice(0, 10) !== value) {

            $("#dateMsg")
                .text("⚠️ Please enter a valid date.")
                .css("color", "red")
                .show();
            return false;
        }

        // Normalize today to midnight in local time
        let today = new Date();
        today.setHours(0, 0, 0, 0);

        // Require a strictly future date
        if (selectedDate <= today) {
            $("#dateMsg")
                .text("⚠️ Please select a future date.")
                .css("color", "red")
                .show();
            return false;
        }

        $("#dateMsg")
            .text("✅ Valid event date!")
            .css("color", "green")
            .show();
        return true;
    }

    function validateDescription() {
        let value = description.val().trim();

        // Description is optional
        $("#descriptionMsg")
            .text(value === ""
                ? "Description is optional."
                : "Description accepted.")
            .css("color", "green")
            .show();
        return true;
    }

    // --------------------------------
    //      FORM SUBMISSION
    // --------------------------------

    form.on("submit", function (event) {
        event.preventDefault();

        // Validate all fields
        let titleValid = validateTitle();
        let dateValid = validateDate();
        let descriptionValid = validateDescription();

        // Check if overall form is valid
        if (titleValid && dateValid && descriptionValid) {

            // Create event object
            let newEvent = {
                title: title.val().trim(),
                date: date.val(),
                description: description.val().trim()
            };
            // Add event to global array
            events.push(newEvent);

            // Display success message
            $("#formMsg")
                .text("Success! Your event has been added.")
                .css("color", "green");

            // Display events in console
            console.log("Current events array:", events);
            // make it more readable in the console
            console.table(events);

            // Clear form fields
            form[0].reset();
            // Hide validation messages
            $(".field-message").hide();
        } else {
            // Display general message
            $("#formMsg")
                .text("Please correct the errors before submitting.")
                .css("color", "red");
        }
    });

    // --------------------------------
    // CLEAR BUTTON
    // --------------------------------

    $("#removeEventButton").on("click", function () {
        form[0].reset();
        $("#formMsg").text("");

        // Hide validation messages
        $(".field-message").hide();
    });

});