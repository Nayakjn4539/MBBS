---
status: pending
tags: []
subject: Anesthesia
topic: Local Anesthetics
up: 134
---

# Tumescent Anesthesia

Tumescent anesthesia is a specialized regional anesthesia technique characterized by the subcutaneous infusion of exceptionally large volumes of very dilute local anesthetic. It is highly favored in plastic and cosmetic procedures to provide both extensive regional analgesia and profound hemostasis.

### Core Components of the Tumescent Solution
The success of tumescent anesthesia relies on a highly specific, dilute chemical mixture injected directly into the subcutaneous tissue. The primary components include:
*   **Lignocaine (Lidocaine):** Serves as the primary anesthetic, utilized at an extremely low concentration (typically around 0.1%).
*   **Adrenaline (Epinephrine):** Acts as a potent vasoconstrictor. This serves two vital purposes: it provides a virtually bloodless surgical field, and it significantly slows the systemic absorption of the local anesthetic into the bloodstream.
*   **Hyaluronidase:** An enzyme that breaks down hyaluronic acid in connective tissue, allowing the massive volume of fluid to spread easily and uniformly throughout the targeted anatomical area.

**Mnemonic:** To easily remember the mixture components, think of **LAH** (as in singing *La-La-LAH* while the fat melts away): **L**ignocaine, **A**renaline, **H**yaluronidase.

### Pharmacokinetics and Dosing Limits
The most striking, and heavily tested, feature of tumescent anesthesia is the massive total dose of local anesthetic that can be safely utilized due to altered pharmacokinetics.
*   **Elevated Maximum Dose:** The maximum toxic dose for lignocaine in a tumescent mixture is drastically increased to **35 to 55 mg/kg**. To put this in perspective, this is up to eight times larger than the standard recommended doses for typical peripheral nerve blocks or tissue infiltration.
*   **Delayed Peak Plasma Concentration:** Despite the massive doses administered, plasma lidocaine concentrations generally remain within a safe range. This safety margin exists because the large volume of fluid and intense adrenaline-induced vasoconstriction make systemic absorption extraordinarily slow. Consequently, plasma concentrations do not reach their peak until **more than 12 hours** after the injection. 

### Clinical Indications
This technique is primarily reserved for procedures where vast areas of superficial tissue require anesthesia, fluid expansion, and hemostasis:
*   Liposuction (injected directly into the targeted fat deposits).
*   General cosmetic and plastic surgical procedures.
*   Breast surgeries.
*   Abdominal surgeries.

### Complications and Clinical Precautions
While multiple case series support the general safety of tumescent anesthesia, it is entirely dependent on strict adherence to dosing guidelines.
*   **Delayed Postoperative Toxicity:** Because of the delayed absorption curve, the peak concentration of the anesthetic—and therefore the highest risk for toxicity—often occurs well into the postoperative period. 
*   **Danger of Additive Dosing:** A severe toxic reaction can be triggered if the patient receives additional doses of other local anesthetics the following day. These additional doses compound with the delayed peak of the tumescent lidocaine, pushing blood plasma levels into the toxic range.
*   **Facility Readiness:** Local Anesthetic Systemic Toxicity (LAST) remains the most feared complication. Any healthcare facility performing tumescent anesthesia must possess the necessary resources and established protocols to immediately recognize and treat LAST.

### Quick Review Table: Tumescent Anesthesia

| Clinical Aspect | Essential Details |
| :--- | :--- |
| **Definition** | Subcutaneous infiltration of massively large volumes of highly diluted local anesthetic. |
| **Solution Components** | <ul><li>**L**: Lignocaine (~0.1% concentration)</li><li>**A**: Adrenaline (prolongs block, prevents bleeding)</li><li>**H**: Hyaluronidase (promotes tissue spread)</li></ul><br>*All three work synergistically to provide safe, widespread coverage.* |
| **Maximum Safe Dose** | **35 to 55 mg/kg** of Lignocaine (up to 8-fold higher than standard infiltration limits). |
| **Peak Plasma Absorption** | Highly delayed; peaks **>12 hours** post-injection, shifting the toxicity window to the postoperative phase. |
| **Primary Surgeries** | Liposuction, breast surgery, abdominal surgery, and various cosmetic procedures. |
| **Major Precaution** | High risk of LAST if additional local anesthetics are administered the next day; facilities must have strict LAST rescue protocols in place. |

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
