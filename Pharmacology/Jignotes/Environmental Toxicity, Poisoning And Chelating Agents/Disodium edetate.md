---
status: pending
tags: []
subject: Pharmacology
topic: Environmental Toxicity, Poisoning And Chelating Agents
up: 1378
---

# Disodium edetate

### Disodium Edetate and Calcium Disodium Edetate (EDTA)

**1. Core Concept & Chemical Distinction**
*   **Ethylenediaminetetraacetic acid (EDTA)** is a potent chelating agent utilized in the management of heavy metal poisoning. 
*   **Crucial Clinical Distinction:**
    *   **Calcium disodium edetate (CaNa2 EDTA):** Specifically utilized for [[lead poisoning]]. It is saturated with calcium, meaning it will *not* chelate calcium from the blood, thereby preventing [[hypocalcemia]]. It specifically exchanges its calcium ion for a heavy metal ion (like lead) which possesses a higher binding affinity.
    *   **Disodium edetate (Na2 EDTA):** Lacks calcium. If administered intravenously, it actively chelates serum calcium, leading to profound and potentially fatal hypocalcemia. It was historically used for severe [[hypercalcemia]] or digitalis toxicity but is now largely obsolete for these purposes due to safer alternatives.

**2. Mechanism of Action**
*   Acts as a highly effective **chelator**.
*   Forms stable, non-toxic, and soluble ring-complexes (chelates) with heavy metals (primarily lead).
*   The newly formed complex is then readily excreted by the kidneys via [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]], accelerating the removal of the toxic metal from the body.

> [!warning] Diagram Alert
> Flowchart demonstrating the chemical exchange of calcium for lead in CaNa2EDTA and its subsequent renal excretion pathway

**3. Clinical Indications**
*   **Lead Poisoning (Plumbism):**
    *   Calcium disodium edetate is standard therapy for severe lead poisoning (when blood lead levels > 45 µg/dL) or lead encephalopathy.
    *   It is often combined with **[[Dimercaprol]] (BAL)** in severe cases or encephalopathy. Dimercaprol is administered first to prevent the mobilization of lead into the [[central nervous system]].
*   **Hypercalcemia (Historical):**
    *   Disodium edetate was used for rapid reduction of serum calcium but has been replaced by safer alternatives like [[bisphosphonates]] and [[calcitonin]].

**4. Pharmacokinetics**
*   **Absorption:** Poorly absorbed orally. (Oral administration is contraindicated as it can paradoxically increase the absorption of residual lead from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]).
*   **Administration:** Administered parenterally (usually by slow intravenous infusion or deep intramuscular injection).
*   **Distribution:** Distributes primarily in the [[extracellular fluid]] compartment. It does not easily cross the Blood-Brain Barrier (which necessitates the adjunctive use of Dimercaprol for treating CNS lead toxicity).
*   **Excretion:** Eliminated rapidly and almost completely unchanged via the kidneys. Efficient excretion strictly requires adequate [[Renal Function Tests|renal function]].

**5. Adverse Effects**
*   **Nephrotoxicity:** The most serious and dose-limiting side effect. It can cause severe renal tubular necrosis. The risk is minimized by maintaining adequate hydration, ensuring high urine output, and limiting the daily dose and duration of therapy (typically administered for 5 days maximum before a rest period).
*   **Hypocalcemia & Tetany:** Exclusively a major risk if Disodium edetate (Na2EDTA) is mistakenly administered instead of Calcium disodium edetate.
*   **Systemic symptoms:** [[Fever]], chills, myalgia, malaise, and fatigue (frequently associated with heavy metal mobilization and excretion).
*   **Local reactions:** [[Thrombophlebitis]] (with IV use) or severe pain at the injection site (with IM use).
*   **Cardiac Effects:** T-wave inversion and other ECG conduction abnormalities.

**6. Contraindications & Precautions**
*   **Anuria / Severe Renal Impairment:** Since the heavy metal chelate is excreted renally, renal failure will lead to the toxic accumulation of the metal-chelate complex.
*   **Caution in Lead Encephalopathy:** Should *never* be used as monotherapy for encephalopathy; it must be preceded by Dimercaprol to prevent redistributing lead from bone stores into the brain.

**7. Mnemonic**
To remember the key features of EDTA, use the **EDTA** mnemonic:
*   **E**xcretes lead (CaNa2EDTA is the drug of choice)
*   **D**amages kidneys (Nephrotoxicity is the main side effect)
*   **T**etany risk (if Disodium edetate is used by mistake)
*   **A**lways pair with BAL (Dimercaprol) for encephalopathy

**Summary of Edetate Derivatives**

| Feature | Calcium Disodium Edetate (CaNa2EDTA) | Disodium Edetate (Na2EDTA) |
| :--- | :--- | :--- |
| **Primary Use** | Lead poisoning | Severe hypercalcemia (Obsolete) |
| **Effect on Serum Calcium** | No effect (already saturated with Calcium) | Profoundly lowers serum calcium |
| **Risk of Tetany/Arrhythmia** | Very Low | Very High |
| **Standard Administration** | IV or IM | Slow IV |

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
