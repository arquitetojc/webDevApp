/*
 * Student Name: Jose-Claudio Oliveira Jr
 * Student ID: 041 008 759
 * Course: CST8209 - Web Programming I
 * Semester: Fall 2026
 * Assignment: 3 (Calendar of Events - Part 3)
 * Date Submitted: 26 Nov 2026
 */

// declare an object Calendar
function Calendar(elem) {

	// HTML element in which to display the calendar
	this.elem = $(elem);

	// array containing list of names of the days of the week
	this.dayNames = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];

	this.getMonth = function (monthIndex) {

		function getMonth(monthIndex) {
			switch (monthIndex) {
				case 0:
					return "January";
				case 1:
					return "February";
				case 2:
					return "March";
				case 3:
					return "April";
				case 4:
					return "May";
				case 5:
					return "June";
				case 6:
					return "July";
				case 7:
					return "August";
				case 8:
					return "September";
				case 9:
					return "October";
				case 10:
					return "November";
				case 11:
					return "December";
				// if the monthIndex is not a number, or is an invalid value, return the string "Unknown"
				default:
					return "Unknown";
			}
		}

		console.log("Current month is " + getMonth(monthIndex)); // GATE 1
		return getMonth(monthIndex);
	}

		this.getDaysInMonth = function (monthIndex, year) {

			function getDaysInMonth(monthIndex, year) {
				if (!Number.isInteger(monthIndex) || !Number.isInteger(year)) { // fixed the condition to check if monthIndex and year are integers
					return -1;
				} else {
					if (monthIndex < 0 || monthIndex > 11 || year < 0) { // same as above, but checks if monthIndex and year are negative
						return -1;
					}
				}
				switch (monthIndex) {
					case 0:
						return 31;
					case 1:
						//  1. If the year is evenly divisible by 4, go to step 2. Otherwise, go to step 5.
						if (year % 4 === 0) {
							//  2. If the year is evenly divisible by 100, go to step 3. Otherwise, go to step 4.
							if (year % 100 === 0) {
								//  3. If the year is evenly divisible by 400, go to step 4. Otherwise, go to step 5.
								if (year % 400 === 0) {
									return 29;
								} else {
									return 28;
								}
							} else {
								//  4. The year is a leap year (it has 366 days).
								return 29;
							}
						} else {
							//  5. The year is not a leap year (it has 365 days).
							return 28;
						}
					case 2:
						return 31;
					case 3:
						return 30;
					case 4:
						return 31;
					case 5:
						return 30;
					case 6:
						return 31;
					case 7:
						return 31;
					case 8:
						return 30;
					case 9:
						return 31;
					case 10:
						return 30;
					case 11:
						return 31;
					default:
						return -1;
				}
			}
		console.log("This month has " + getDaysInMonth(monthIndex, year) + " days"); // GATE 2
		return getDaysInMonth(monthIndex, year);
		}

		// method display generates calendar HTML
		// the displayDate parameter indicates the year and month to render (display)
		this.display = function (displayDate = new Date()) {


			console.log("Display date:", displayDate); // GATE 3


			// clear the calendar element
			this.elem.empty(); // converted into jQuery;

			// get the number of days in the month
			let daysInMonth = this.getDaysInMonth(displayDate.getMonth(), displayDate.getFullYear());


			// get array of days to display
			let days = [];
			for (let i = 1; i <= daysInMonth; i++) {
				days.push(new Date(displayDate.getFullYear(), displayDate.getMonth(), i));
			}
			console.log("Loop days length: " + daysInMonth);

			let table = $("<table>"); // converted into jQuery;
			let thead = $("<thead>"); // converted into jQuery;
			let tbody = $("<tbody>"); // converted into jQuery;

			let headerRow = $("<tr>"); // converted into jQuery;;
			let prevCell = $("<td>"); // converted into jQuery;

			// Requirement 9 - function to handle onclick
			const handleMonthChange = (year, month) => {
				this.display(new Date(year, month));
			};

			// event handler jQuery example:
			let prevMonthBtn = $("<button>")  // converted
				.val("Previous Month")
				.text("<<")
				.on("click", () => {
					handleMonthChange(displayDate.getFullYear(), displayDate.getMonth() - 1
					);
				});

			prevCell.append(prevMonthBtn);
			headerRow.append(prevCell);

			let monthCell = $("<td>").attr("colspan", 5); // converted into jQuery;

			let heading = $("<h1>").text( // converted into jQuery;
				this.getMonth(displayDate.getMonth()) + " " + displayDate.getFullYear());
			monthCell.append(heading);
			headerRow.append(monthCell);

			let nextMonth = $("<td>"); // converted into jQuery;
			let nextMonthBtn = $("<button>") // converted into jQuery;
                .text('>>')
				.val("Next Month")

				.on("click", () => {
				handleMonthChange(displayDate.getFullYear(), displayDate.getMonth() + 1)
			})
			nextMonth.append(nextMonthBtn);
			headerRow.append(nextMonth);

			thead.append(headerRow);

			let dayRow = $("<tr>"); // converted into jQuery;
			for (const elem of this.dayNames) {
				let th = $("<th>").text(elem); // converted into jQuery;
				dayRow.append(th);
			}
			thead.append(dayRow); // converted into jQuery;

			let weekRow = $("<tr>"); // converted into jQuery;

			for (let i = 0; i < days[0].getDay(); i++) {
				let emptyCell = $("<td>"); // converted into jQuery;
				weekRow.append(emptyCell);
			}

			for (let i = 0; i < days.length; i++) {
				// if this day is a Sunday, end the previous week table row, and start a new row
				if (days[i].getDay() == 0) {
					tbody.append(weekRow); // converted into jQuery;
					weekRow = $("<tr>"); // converted into jQuery;
				}

				// create a table cell with the CSS class "day", and the text value of the day of the month
				let dayCell = $("<td>") // converted into jQuery;
					.addClass("day")
					.text(days[i].getDate()); // following jQuery logic;
				weekRow.append(dayCell);
			}
			// last week of month empty cells to fill the week
			// create an empty table cell for each blank day
			for (let i = days.at(-1).getDay() + 1; i < 7; i++) {
				let emptyCell = $("<td>"); // converted into jQuery;
				weekRow.append(emptyCell);
			}
			tbody.append(weekRow);
			table.append(thead);
			// end the table body section and calendar table
			table.append(tbody); 

			// output the calendar to the HTML element
			this.elem.append(table);
		}
	}

// declare an instance of Calendar
	const cal = new Calendar($("#calendar")); // converted into jQuery;

// call the display() method
	cal.display();




