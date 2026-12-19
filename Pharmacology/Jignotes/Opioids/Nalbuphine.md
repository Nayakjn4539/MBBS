---
status: pending
tags: []
subject: Pharmacology
topic: Opioids
up: 547
---

# Nalbuphine

### Classification and Mechanism of Action
* Nalbuphine is classified as a mixed agonist-antagonist opioid. 
* It is a structural analogue of the pure opioid antagonist [[naloxone]].
* **Receptor Profile:** It acts as a strong kappa-opioid receptor agonist ($\kappa$ agonist) and a weak mu-opioid receptor antagonist ($\mu$ antagonist).

> [!warning] Diagram Alert
> Flowchart illustrating the dual mechanism of Nalbuphine, showing stimulation of kappa receptors leading to analgesia and competitive antagonism at mu receptors preventing pure agonist binding

### Pharmacokinetics
* **Routes of Administration:** It is typically administered via intravenous injection (IV), intramuscular injection (IM), or subcutaneous injection (SC).
* **Bioavailability:** It is only 20% to 25% as potent when administered orally compared to intramuscular administration.
* **Metabolism & Excretion:** Nalbuphine undergoes extensive liver metabolism. 
* **Half-life:** The plasma half-life ($t_{1/2}$) is approximately 2 to 3 hours.
* **Dosing:** The standard analgesic dose is 10 to 20 mg every 4 to 6 hours, with a maximum daily dose ranging from 40 to 160 mg.

### Pharmacological Effects
#### Analgesia
* Nalbuphine is a potent analgesic, with an intramuscular dose of 10 mg providing equianalgesic pain relief to 10 mg of [[morphine]], accompanied by a similar onset and duration of action.
* It is a more potent analgesic than the related mixed agonist-antagonist [[pentazocine]].

#### Respiratory Effects
* At standard doses, nalbuphine induces respiratory depression comparable to equianalgesic doses of morphine.
* **Ceiling Effect:** A unique feature of nalbuphine is its pronounced ceiling effect; increasing the intramuscular dosage beyond 30 mg produces no further respiratory depression or [[analgesia]].

#### Cardiovascular Effects
* Unlike pentazocine and [[butorphanol]], nalbuphine does not trigger sympathetic stimulation.
* It is highly hemodynamically stable, as it does not significantly alter systemic blood pressure or increase [[cardiac index]], pulmonary arterial pressure, or cardiac work.

### Adverse Effects
* **Standard Doses (≤10 mg):** Common side effects are generally mild and primarily include [[sedation]], [[Sweating Mechanism|sweating]], and headache. At recommended doses, it produces far fewer dysphoric side effects compared to pentazocine.
* **High Doses (e.g., 70 mg):** Markedly high doses can induce psychotomimetic effects such as dysphoria, racing thoughts, hallucinations, nightmares, anxiety, and distortions of body image.

### Tolerance, Dependence, and Withdrawal
* Prolonged administration can eventually lead to physical dependence.
* However, its abuse potential and associated drug-seeking behavior are considered low and similar to pentazocine.
* **Withdrawal Precipitation:** Because of its weak mu-opioid receptor antagonist properties, administering nalbuphine to patients physically dependent on pure mu-opioid receptor agonists (like morphine) can precipitate acute opioid withdrawal. A brief drug-free interval is strongly recommended before initiating nalbuphine in these dependent patients.

### Clinical Indications
* It is highly indicated for postoperative pain and other moderately severe pain conditions requiring a parenteral opioid.
* Because it lacks adverse cardiovascular effects, it is considered highly safe for pain management in patients with [[Myocardial Infarction)|myocardial infarction]] (MI) and stable coronary artery disease.

### Comparison: Nalbuphine vs. Pentazocine

| Feature | Nalbuphine | Pentazocine |
| :--- | :--- | :--- |
| **Receptor Profile** | Strong $\kappa$ agonist, weak $\mu$ antagonist | Partial agonist at both $\mu$ and $\kappa$ receptors |
| **Cardiovascular Effects** | Stable; no sympathetic stimulation | High doses increase [[blood pressure]] and heart rate |
| **Dysphoric Side Effects** | Few at standard therapeutic doses | More prominent and common |
| **Safe in Myocardial Infarction?** | Yes | No (due to increased cardiac work) |

### Mnemonic
To easily recall the critical features of this drug, remember **NALBU**:
* **N**o cardiac stress (Safe to use in myocardial infarction).
* **A**ntagonist at mu / Agonist at kappa.
* **L**ow abuse potential.
* **B**reathing limit (ceiling effect limits respiratory depression at 30 mg).
* **U**npleasant thoughts (psychotomimetic effects like dysphoria and hallucinations emerge at high doses).

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
