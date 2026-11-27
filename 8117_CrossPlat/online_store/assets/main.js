/*
 * Student Name: Jose-Claudio Oliveira
 * Student ID: 041 008 759
 * Course: CST8117 - Cross-Platform Web Design
 * Semester: Fall/2026
 * Assignment: Online Store
 * Date Submitted: 11/Nov/2026
 */

function isValidEmail(email) {
    // source: https://www.geeksforgeeks.org/javascript/how-to-validate-email-address-using-regexp-in-javascript/
    const regex = /^[A-Za-z][A-Za-z0-9._-]{1,}@[A-Za-z0-9._-]{1,}\.[A-Za-z0-9._-]{2,}$/;
    return regex.test(email);
    // verified using regex101.com (https://regex101.com/)
}

console.log(isValidEmail("myEmail1@email.com")); // true
console.log(isValidEmail("my.Email1@e-mail.com")); // true
console.log(isValidEmail("myEmail1@email.c")); // false
console.log(isValidEmail("m@email1.com")); // false
console.log(isValidEmail(1)); // false
console.log(isValidEmail(true)); // false
console.log(isValidEmail("myEmail1@com")); // false
console.log(isValidEmail("my_Email1@e.com")); // true
console.log(isValidEmail("1m@email.com")); // false
console.log(isValidEmail("my!Email@email.com")); // false


function isAgeOfMajority(birthyear, birthMonth, birthDay) {
    // source: https://www.w3schools.com/js/js_dates.asp
    // another: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date
    // 5.1 Validate parameters
    if (typeof birthyear !== 'number' || birthyear < 1920 || birthyear > 2010) {
        return false;
    }
    if (typeof birthMonth !== 'number' || birthMonth < 1 || birthMonth > 12) {
        return false;
    }
    if (typeof birthDay !== 'number' || birthDay < 1 || birthDay > 31) {
        return false;
    }
    // 5.2.1 Required js objects
    const TODAY = new Date();
    // 5.2.2 Concatenate to string in format YYYY/MM/DD (official format used in Canada) before passing.
    var birthdatestring = birthYear + "/" + birthMonth + "/" + birthDay;
    var birthdate = new Date(birthdatestring);

    // 5.2.2.1 What are the possible return values from the Date constructor?
    // source: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date
    // From the date constructor we can capture:
    // - Date() in the string format (ISO 8601)
    // - Year (YYYY)
    // - Month (MM)
    // - Day (DD)
    // - Day of the week (DDD)
    // - Hours (HH)
    // - Minutes (MM)
    // - Seconds (SS)
    // - Milliseconds (SSS)

    // 5.2.2.2 Why concatenate them into a string, instead of simply passing each number to the constructos as an individual date part?
    // source: https://www.w3schools.com/js/js_dates.asp
    // Because the Date constructor expects a string in the format YYYY-MM-DD, so we need to concatenate the numbers into a string.

    // 5.2.3 Calculate age

    // check date
    if (isNaN(birthdate.getTime()) || birthdate.getFullYear() !== birthYear || birthdate.getMonth() + 1 !== birthMonth || birthdate.getDate() !== birthDay) {
        return false;
    }
    // source: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Representing_dates_times
    var differenceInMilliseconds = TODAY.getTime() - birthdate.getTime();
    var differenceInDays = differenceInMilliseconds / (24 * 60 * 60 * 1000);
    if (differenceInDays > 6570) {
        return true;
    }
    // 5.2.4 Otherwise, return false
    return false;
}

console.log(isAgeOfMajority(2005,2,25)); // true – just old enough
console.log(isAgeOfMajority(1997,2,29)); // false – not a leap year
console.log(isAgeOfMajority(2008,5,1)); // false <-- this should be TRUE
console.log(isAgeOfMajority(2000,1,1)); // true
console.log(isAgeOfMajority(1980,12,31)); // true
console.log(isAgeOfMajority("1980","12",31)); // false – wrong data type in parameter
console.log(isAgeOfMajority(2015,12,26)); // false