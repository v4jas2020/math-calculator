const percentageForm = document.getElementById("percentage-form");
if (percentageForm) {
    const mode = document.getElementById("percentage-operation");
    const first = document.getElementById("percentage-a");
    const second = document.getElementById("percentage-b");
    const labelA = document.getElementById("percentage-label-a");
    const labelB = document.getElementById("percentage-label-b");
    const errorBox = document.getElementById("percentage-error");
    const resultSection = document.getElementById("percentage-result");
    const stepsBox = document.getElementById("percentage-steps");
    const answerBox = document.getElementById("percentage-answer");
    const submitButton = percentageForm.querySelector('[type="submit"]');
    const copyStatus = document.getElementById("percentage-copy-status");

    let lastResult = null;

    const fields = {
        of: ["percentageFieldPercent", "percentageFieldNumber"],
        what_percent: ["percentageFieldPart", "percentageFieldTotal"],
        increase: ["percentageFieldOriginal", "percentageFieldPercent"],
        decrease: ["percentageFieldOriginal", "percentageFieldPercent"],
        change: ["percentageFieldOriginal", "percentageFieldNew"]
    };

    function updateLabels() {
        const [a, b] = fields[mode.value];
        labelA.textContent = t(a);
        labelB.textContent = t(b);
    }

    function clearResult() {
        lastResult = null;
        resultSection.hidden = true;
        errorBox.textContent = "";
        copyStatus.textContent = "";
        if (window.MathJax?.typesetClear) {
            window.MathJax.typesetClear([stepsBox, answerBox]);
        }
    }
    async function render(result) {
        await waitForMathJax();
        if (window.MathJax.typesetClear) {
            window.MathJax.typesetClear([stepsBox, answerBox]);
        }
        stepsBox.replaceChildren();
        answerBox.replaceChildren();
    }
    async function render(result) {
        await waitForMathJax();
        if (window.MathJax.typesetClear) {
            window.MathJax.typesetClear([stepsBox, answerBox]);
        }
        stepsBox.replaceChildren();
        answerBox.replaceChildren();
        result.steps.forEach((step, index) => {
            const section = document.createElement("section");
            section.className = "percentage-step";
            const heading = document.createElement("h3");
            heading.textContent = `${index + 1}) ${t(step.title)}`;
            const math = document.createElement("div");
            math.className = "percentage-math";
            math.textContent = `\\[${step.latex}\\]`;
            section.append(heading, math);
            stepsBox.appendChild(section);
        });
        answerBox.textContent =
            `\\[\\boxed{${result.final_answer_latex}}\\]`;
        resultSection.hidden = false;
        await window.MathJax.typesetPromise([stepsBox, answerBox]);
    }
    mode.addEventListener("change", () => {
        updateLabels();
        clearResult();
    })
    document.querySelectorAll(".percentage-example").forEach(button => {
        button.addEventListener("click", () => {
            mode.value = button.dataset.mode;
            first.value = button.dataset.a;
            second.value = button.dataset.b;
            updateLabels();
            clearResult();
        });
    });
    percentageForm.addEventListener("submit", async event => {
        event.preventDefault();
        if (submitButton.disabled) return;
        submitButton.disabled = true;
        clearResult();

        try {
            if (!first.value || !second.value) {
                throw new Error(t("percentageMissing"));
            }

            const equation =
                `${mode.value}|${first.value}|${second.value}`;
            const result = await requestSolution("percentages", equation);
            await render(result);
            lastResult = result;
        } catch (error) {
            resultSection.hidden = true;
            errorBox.textContent = t(error.message || "calculationFailed");
        } finally {
            submitButton.disabled = false;
        }
    });

    document.getElementById("percentage-clear").addEventListener(
        "click", () => {
            percentageForm.reset();
            updateLabels();
            clearResult();
            first.focus();
        }
    );
    document.getElementById("percentage-copy").addEventListener(
        "click", async () => {
            if (!lastResult || resultSection.hidden) return;

            try {
                await navigator.clipboard.writeText(lastResult.answer);
                copyStatus.textContent = t("copied");
            } catch {
                copyStatus.textContent = t("copyFailed");
            }
        }
    );

    document.addEventListener("languagechange", () => {
        updateLabels();
        if (lastResult) {
            render(lastResult).catch(error => {
                errorBox.textContent = error.message;
            });
        }
    });

    updateLabels();
}
