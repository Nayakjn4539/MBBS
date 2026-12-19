---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacodynamics
up: 39
---
# Potency and Efficacy

### Drug Potency

*   **Definition:** Drug Potency is a measure of the amount of a drug (dose or concentration) required to produce a specific magnitude of effect. 
*   **Key Indicator:** It is most commonly expressed using the **EC50** (effective concentration producing 50% of the maximum effect) or **ED50** (median effective dose).
*   **Inverse Relationship:** The *lower* the EC50 or ED50 value, the *higher* the drug potency. This means a smaller dose is needed to achieve the desired therapeutic effect.
*   **Graphical Representation:** On a Dose-Response Curve, potency is indicated by the position of the curve along the **dose axis (X-axis)**. A curve positioned further to the right indicates a lower potency.
*   **Clinical Significance:** Generally, potency is of little clinical significance unless the required dose is so large that it becomes difficult or impractical to administer to the patient. 
*   **Example:** Candesartan (therapeutic dose range 4–32 mg) is more potent than Irbesartan (therapeutic dose range 75–300 mg) because it requires a significantly lower dose to achieve [[blood pressure]] control.

### Drug Efficacy (Maximal Efficacy)

*   **Definition:** Drug Efficacy refers to the **maximum magnitude of response** (or maximal effect) a drug can produce when it interacts with a receptor.
*   **Determinants:** It depends on the total number of drug-receptor complexes formed and the **intrinsic activity** of the drug (its inherent ability to activate the receptor and initiate a cellular response).
*   **Key Indicator:** Denoted as **Emax**, which assumes the drug occupies 100% of the available receptor sites and no further increase in response can be observed.
*   **Graphical Representation:** On a Dose-Response Curve, efficacy is represented by the **height of the curve (Y-axis)**.
*   **Clinical Significance:** Efficacy is a much more clinically useful and important characteristic than potency. A drug with greater efficacy is far more therapeutically beneficial because it determines the absolute limit of relief or physiological change the drug can provide to the patient.

> [!warning] Diagram Alert
> Log dose-response curve showing multiple drugs. Plot Drug A and Drug B reaching the same maximal height (equal efficacy) but Drug A is shifted further left on the X-axis (higher potency). Plot Drug C shifted further right (lower potency) and reaching a lower maximal height on the Y-axis (lower efficacy).

### Comparison: Potency vs. Efficacy

| Feature | Drug Potency | Drug Efficacy |
| :--- | :--- | :--- |
| **Definition** | Amount of drug needed for a given effect | Maximum effect a drug can produce |
| **Determined by** | Affinity for the receptor | Intrinsic activity at the receptor |
| **Graph Axis** | X-axis (Position/Shift) | Y-axis (Height/Ceiling) |
| **Measurement Parameter** | EC50 or ED50 | Emax |
| **Clinical Importance**| Less important (guides dosing magnitude) | Highly important (guides therapeutic choice limit) |

### Independent Variation of Potency and Efficacy

Potency and efficacy are distinct pharmacological properties that vary independently of one another; high potency does not guarantee high efficacy, and vice versa.

*   **[[Aspirin#Aspirin|Aspirin]] vs. [[Morphine]]:** Aspirin is less potent *and* less efficacious as an analgesic compared to Morphine.
*   **[[Pethidine]] vs. Morphine:** Pethidine is less potent than Morphine (e.g., requires 100 mg vs 10 mg) but is **equally efficacious** as an analgesic.
*   **[[Furosemide]] vs. [[Metolazone]]:** Furosemide is less potent but **more efficacious** as a diuretic compared to Metolazone; it produces a powerful diuresis that no dose of Metolazone can achieve.
*   **[[Anticonvulsants|Diazepam]] vs. Pentobarbitone:** Diazepam is more potent but **less efficacious** as a CNS depressant compared to Pentobarbitone.

### Mnemonics

**"Potency is the PRICE, Efficacy is the PRIZE"**
*   The **PRICE** (Potency) is how much dose you have to "pay" to get an effect. 
*   The **PRIZE** (Efficacy) is the maximum overall benefit (effect) you can walk away with. You always want the biggest prize, regardless of the price. 

**"PO-X, EF-Y"**
*   **PO**tency is measured on the **X**-axis (Left/Right position).
*   **EF**ficacy is measured on the **Y**-axis (Up/Down height).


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
