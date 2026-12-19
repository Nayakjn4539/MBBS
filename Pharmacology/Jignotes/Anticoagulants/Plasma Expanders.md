---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 721
---

# Plasma Expanders

*Please note: The detailed pharmacology of plasma expanders is not from my sources (which only mention the topic briefly in chapter indices and competency maps). I have provided this comprehensive response using outside medical knowledge, and you may want to independently verify this information.*

### Plasma Expanders

**Definition:** Plasma expanders are high-molecular-weight substances that exert colloidal osmotic pressure (oncotic pressure) to retain fluid within the intravascular compartment. They are primarily used to restore and maintain circulating [[Blood Volume Measurement|blood volume]] in emergency volume-depleted conditions.

> [!warning] Diagram Alert
> Flowchart illustrating the distribution of crystalloids vs. colloids in the intravascular and extravascular fluid compartments

### Ideal Properties of a Plasma Expander
*   **Iso-oncotic** with human plasma.
*   Stays entirely within the intravascular space and does not easily cross the capillary membrane.
*   Metabolized and excreted slowly to maintain volume expansion.
*   Non-antigenic, non-toxic, and non-pyrogenic.
*   Does not interfere with [[blood grouping]] and [[Cross Matching and Principles of Blood Transfusion#Cross-Matching|cross-matching]].
*   Stable at room temperature.

*Mnemonic for types of Plasma Expanders:* **H**uge **D**rops **H**elp **G**uard (Volume)
*   **H**uman Albumin
*   **D**extrans
*   **H**ydroxyethyl Starch (Hetastarch)
*   **G**elatin products (Haemaccel)

### Classification & Major Types

| Type | Examples | Key Features |
| :--- | :--- | :--- |
| **Natural Colloids** | Human Albumin, [[Blood\|Fresh Frozen Plasma]] | Expensive, highly effective, carries no risk of disease transmission if sterilized properly. |
| **Synthetic Colloids** | Dextrans, Hydroxyethyl starch, Gelatin derivatives | Cheaper, widely available, varying half-lives, carries some risk of [[anaphylaxis]] or [[Clotting Factors\|coagulopathy]]. |

#### 1. Human Albumin
*   **Source:** Obtained from pooled human plasma. Available as 5% (iso-oncotic) and 20% (hyper-oncotic) solutions.
*   **Mechanism:** Provides 80% of normal plasma colloidal osmotic pressure.
*   **Advantages:** Does not interfere with blood cross-matching. Free of risk from [[hepatitis B]], [[hepatitis C]], and [[HIV  AIDS|HIV]] transmission due to rigorous heat treatment.
*   **Uses:** Acute hypovolemia, severe [[burns]], hypoproteinemia (e.g., [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]], [[Primary Biliary Cirrhosis|liver cirrhosis]]).

#### 2. Dextrans
*   **Source:** Biosynthetic polysaccharides produced by the bacteria *Leuconostoc mesenteroides*.
*   **Types:**
    *   **Dextran 70** (MW 70,000): Long-acting volume expander (stays in circulation for up to 24 hours).
    *   **Dextran 40** (MW 40,000): Short-acting. Acts as a "flow promoter" by reducing blood viscosity and preventing erythrocyte sludging in the microcirculation.
*   **Adverse Effects:**
    *   Can trigger severe anaphylactoid reactions.
    *   **Important:** Coats red blood cells and physically interferes with blood grouping (always draw blood for cross-matching *before* infusing Dextran).
    *   May induce [[acute kidney injury]] or prolong bleeding time.

#### 3. Hydroxyethyl Starch (HES / [[Hetastarch]])
*   **Source:** Synthetic polymer derived from amylopectin.
*   **Mechanism:** Maintains plasma volume for 24-36 hours.
*   **Advantages:** Does not interfere with blood grouping.
*   **Adverse Effects:** Can cause severe pruritus (itching) that lasts for months, interferes with coagulation factors (e.g., [[Coagulation Cascade)|Factor VIII]], [[Platelets\|von Willebrand factor]]), and carries a significant risk of renal toxicity in critically ill patients (e.g., those with sepsis).

#### 4. Gelatin Derivatives (e.g., Haemaccel, Gelofusine)
*   **Source:** Polypeptides produced by the degradation of bovine collagen.
*   **Mechanism:** Short-acting volume expansion (about 12 hours).
*   **Advantages:** Cheap, widely available, does not interfere with blood grouping or [[coagulation]].
*   **Adverse Effects:** High incidence of histamine release leading to flushing, [[urticaria]], and occasionally bronchospasm. 

### Clinical Indications
1.  **[[Hypovolemic shock]]:** Rapid fluid resuscitation due to massive [[haemorrhage]], severe trauma, or major surgery.
2.  **Burn shock:** Massive plasma loss requires immediate colloid replacement.
3.  **Extracorporeal circulation:** Used as priming fluid in [[cardiopulmonary bypass]] or haemodialysis machines.
4.  **Prophylaxis of thromboembolism:** Dextran 40 reduces blood viscosity to prevent [[deep vein thrombosis]] in high-risk surgical patients.

### Contraindications
*   **Severe anaemia:** Expanding plasma volume further dilutes remaining red blood cells, worsening cellular [[hypoxia]].
*   **Congestive heart failure / [[Hemodynamic Pulmonary Edema|Pulmonary edema]]:** A sudden increase in intravascular volume can fatally overload a failing heart.
*   **[[Acute renal failure|Renal failure]]:** Dextrans and HES can accumulate and worsen kidney injury.
*   **Bleeding disorders:** Specifically contraindicated with Dextrans and Hydroxyethyl starch, which actively impair coagulation.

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
