async function analyze() {
    const text = document.getElementById("inputText").value;

    const response = await fetch("/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: text })
    });

    const result = await response.json();

    document.getElementById("result").innerText =
        `Result: ${result.label} (${result.score}%)`;
}
