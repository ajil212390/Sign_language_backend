/* Quiz Admin - Highlight correct answer rows in green */

(function () {
    'use strict';

    function highlightCorrectAnswers() {
        // Find all choice inline rows
        var rows = document.querySelectorAll('.inline-related');

        rows.forEach(function (row) {
            var checkbox = row.querySelector('.field-is_correct input[type="checkbox"]');
            if (!checkbox) return;

            // Apply or remove the green highlight class
            if (checkbox.checked) {
                row.classList.add('correct-answer');
            } else {
                row.classList.remove('correct-answer');
            }

            // Listen for changes
            checkbox.addEventListener('change', function () {
                if (this.checked) {
                    row.classList.add('correct-answer');
                } else {
                    row.classList.remove('correct-answer');
                }
            });
        });
    }

    // Run on page load
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', highlightCorrectAnswers);
    } else {
        highlightCorrectAnswers();
    }

    // Also run when Django adds new inline rows
    if (typeof django !== 'undefined' && django.jQuery) {
        django.jQuery(document).on('formset:added', function () {
            setTimeout(highlightCorrectAnswers, 100);
        });
    }
})();
