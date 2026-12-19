---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1327
---

# Mycophenolate Mofetil

### Mycophenolate Mofetil (MMF)

**Overview & Chemistry**
*   Mycophenolate mofetil (MMF) is a potent immunosuppressant drug used primarily in the prophylaxis of [[organ transplant rejection]]. 
*   It is the 2-morpholinoethyl ester and a prodrug of mycophenolic acid (MPA).

**Mechanism of Action**
> [!warning] Diagram Alert
> Flowchart showing the de novo synthesis pathway of guanine nucleotides, highlighting the specific enzymatic inhibition of Inosine Monophosphate Dehydrogenase (IMPDH) by Mycophenolic Acid and its selective downstream effect on B and T lymphocytes
*   Upon administration, MMF undergoes rapid hydrolysis to its active form, mycophenolic acid (MPA).
*   MPA acts as a selective, noncompetitive, and reversible inhibitor of inosine monophosphate dehydrogenase (IMPDH).
*   **Target Specificity:** IMPDH is a crucial enzyme in the *de novo* pathway of guanine nucleotide synthesis.
*   **Cellular Selectivity:** Unlike other body cells, [[T lymphocytes]] and [[B lymphocytes]] are highly dependent on this *de novo* pathway for cell proliferation because they inherently lack the purine salvage pathway. 
*   **Immunosuppressive Effect:** By starving lymphocytes of guanosine nucleotides, MPA selectively inhibits lymphocyte proliferation, antibody production, cellular adhesion, and cell migration.

**Pharmacokinetics (ADME)**
*   **Absorption:** MMF is rapidly and completely absorbed following oral or intravenous administration. An enteric-coated formulation of MPA is available that resists dissolution in the acidic stomach (pH <5) and delays release until the neutral pH of the intestine, thereby helping to minimize gastrointestinal upset.
*   **Metabolism:** Active MPA is subsequently inactivated in the liver via glucuronidation into mycophenolic acid glucuronide (MPAG).
*   **Half-life:** The elimination half-life of MPA is approximately 16 hours.
*   **Excretion:** The majority of the drug (87%) is excreted in the urine as inactive MPAG. Plasma concentrations of both MPA and MPAG are significantly elevated in patients with renal insufficiency.

**Clinical Indications**
*   **[[Transplant Rejection]] Prophylaxis:** MMF is highly indicated for renal transplantation, liver transplantation, and cardiac transplantation.
    *   It is standardly combined with [[glucocorticoids]] and a calcineurin inhibitor (such as [[cyclosporine]] or [[tacrolimus]]). 
    *   It may also be combined with [[sirolimus]] as a non-nephrotoxic alternative for patients developing renal toxicity from calcineurin inhibitors.
    *   *Note:* MMF should **never** be combined with [[azathioprine]].
*   **Off-Label Uses:** Treatment of various inflammatory and autoimmune conditions, including [[systemic lupus erythematosus]], [[multiple sclerosis]], and [[sarcoidosis]].

**Adverse Effects**
*   **Gastrointestinal (GI):** [[Acute Diarrhoeal Diseases\|Diarrhea]], vomiting, [[Upper GI bleeding|gastrointestinal bleeding]], and general [[Chronic abdominal pain|abdominal pain]]. 
*   **Hematological:** [[Leukopenia]] and [[pure red cell aplasia]].
*   **Infections:** Profound suppression of [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]] increases susceptibility to opportunistic infections, notably sepsis associated with [[cytomegalovirus]] (CMV). Additionally, MMF combined with tacrolimus is associated with the activation of polyoma viruses (like the BK virus), which can trigger [[Glomerulonephritis#Interstitial Nephritis|interstitial nephritis]].
*   **Teratogenicity:** MMF use during pregnancy is contraindicated due to an increased risk of [[congenital anomalies]] and pregnancy loss.

**Drug Interactions**

| Interacting Drug | Mechanism of Interaction | Clinical Consequence |
| :--- | :--- | :--- |
| **Tacrolimus** | Delays the elimination of MMF by impairing the conversion of MPA to MPAG. | Enhances GI toxicity due to elevated free MPA levels. |
| **Antacids** (containing Aluminum/Magnesium) | Decreases the gastrointestinal absorption of MMF. | Reduced efficacy; they should not be administered simultaneously. |
| **[[Cholestyramine]]** | Binds free MPA in the intestines, thereby interfering with [[enterohepatic circulation]]. | Decreases plasma MPA concentrations. |
| **[[Acyclovir]]** / **[[Valganciclovir\|Ganciclovir]]** | Competes directly with MPAG for [[tubular secretion]] in the kidney. | Increases blood concentrations of both MPAG and the antiviral agents (risk compounded in renal insufficiency). |

*Mnemonic for Mycophenolate Mofetil adverse effects:*
**"MMF Causes Leaks"**
*   **M** - Myelosuppression (leukopenia, pure red cell aplasia)
*   **M** - Maternity contraindications (teratogenicity, pregnancy loss)
*   **F** - Fatal infections (cytomegalovirus, BK virus)
*   **C** - Cramps & GI upset
*   **L** - Loose stools (diarrhea)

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
