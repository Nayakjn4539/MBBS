---
status: pending
tags: []
subject: Pharmacology
topic: Androgens And Related Drugs
up: 282
---

# Androgen Preparations

[[Androgens]] are hormones that regulate the development and maintenance of male characteristics. Pharmacologically, these agents, their synthetic derivatives, and drugs that antagonize their effects ([[antiandrogens]]) are widely utilized in various clinical scenarios, including hormone replacement therapy, muscle wasting conditions, and prostate cancer management. 

> [!warning] Diagram Alert
> flowchart showing the synthesis of testosterone, its conversion to dihydrotestosterone by 5-alpha reductase, and the cellular sites of action for androgen receptor antagonists

#### Types of Androgen Preparations
Exogenous androgen preparations are formulated to optimize absorption, duration of action, and targeted therapeutic outcomes, as natural [[testosterone]] is subject to extensive first-pass metabolism.

*   **Oral Preparations:** 
    *   Includes synthetic derivatives like Methyltestosterone.
*   **Transdermal Preparations:** 
    *   Transdermal androgen patches or gels provide a steady, continuous release of the hormone directly into the systemic circulation, avoiding first-pass hepatic metabolism.

---

### Anabolic Steroids

Anabolic steroids are synthetic derivatives of testosterone specifically designed to maximize anabolic (tissue-building) effects while minimizing androgenic (virilizing) properties. These are often used therapeutically to promote weight gain after severe illness, trauma, or chronic infections.

**Important Agents:**
*   Nandrolone decanoate
*   Nandrolone phenylpropionate
*   Stanozolol

---

### Antiandrogens (Androgen Receptor Antagonists)

These drugs competitively inhibit the binding of endogenous androgens to the androgen receptor (AR). They are primarily used in the management of prostate cancer. 

#### First-Generation Nonsteroidal AR Antagonists
*   **Flutamide**
*   **Bicalutamide**
*   **Nilutamide**

#### Second-Generation Nonsteroidal AR Antagonists
These newer agents provide a more robust blockade of the androgen receptor and are indicated for advanced prostate cancer forms, including nonmetastatic castration-resistant and metastatic castration-sensitive prostate cancer.

*   **Enzalutamide**
*   **Apalutamide**
    *   *Pharmacokinetics:* Administered orally with ~100% absolute bioavailability. Peak plasma concentration is reached in 2 hours. Mean elimination half-life is 3 to 4 days.
    *   *Metabolism & Interactions:* It is a strong inducer of CYP3A4 and CYP2C19, and a weak inducer of CYP2C9. Coadministration with substrates of these enzymes must be avoided. It also decreases exposure to medications transported by P-glycoprotein, BCRP, and OAT1B1 (e.g., [[rosuvastatin]]).
    *   *Adverse Effects:* Fatigue, [[Systemic hypertension|hypertension]], rash, hot flush, arthralgia, [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]], and a small risk of [[seizures]] (0.2%, likely due to interaction with the GABAA receptor).

**Mnemonic to remember Antiandrogens (AR Antagonists):**
* "**F**or **B**locking **N**ew **A**ndrogen **E**vents"
* **F**lutamide, **B**icalutamide, **N**ilutamide, **A**palutamide, **E**nzalutamide

---

### Androgen Synthesis Inhibitors

Instead of blocking the receptor, these agents block the enzymatic pathways required for the synthesis of androgens across all tissues (testes, adrenal glands, and within the tumor itself).

*   **Abiraterone**: Works by inhibiting specific enzymes (like CYP17) critical in the steroidogenic pathway, profoundly suppressing testosterone production.

---

### 5-Alpha Reductase Inhibitors

These agents block 5-alpha reductase, the enzyme responsible for converting testosterone into the much more potent [[dihydrotestosterone]] (DHT). They are highly effective in treating [[benign prostatic hyperplasia]] (BPH) and reducing prostate size.

| Drug Name | Standard Dose | Indication |
| :--- | :--- | :--- |
| **[[5-Alpha Reductase Inhibitors\|Finasteride]]** | 0.5 mg/day | Benign prostatic hyperplasia, [[Alopecia Areata\|Alopecia]] |
| **Dutasteride** | 0.5 mg/day | Benign prostatic hyperplasia |

*(Note: In the treatment of BPH, these are often used alongside Alpha 1A blockers such as Silodosin or Tamsulosin for synergistic symptomatic relief.)*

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
