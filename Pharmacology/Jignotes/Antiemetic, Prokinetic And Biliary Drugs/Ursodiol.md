---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 823
---
# **Ursodiol (Ursodeoxycholic Acid)**

**1. Overview**
*   Ursodiol is a naturally occurring secondary bile acid (found in small quantities in humans, but predominantly in bears).
*   It is primarily used as a gallstone dissolution agent and a hepatoprotective drug in specific biliary tract disorders.

**2. Mechanism of Action**
*   **Reduces Hepatic Cholesterol Secretion:** It suppresses the synthesis and secretion of [[cholesterol]] from the liver into the [[bile]].
*   **Decreases Intestinal Absorption:** It inhibits the fractional reabsorption of cholesterol in the small intestine.
*   **Alters Bile Composition:** By reducing cholesterol levels, it shifts bile from a *cholesterol-supersaturated* state to an *unsaturated* state.
*   **Solubilization:** It promotes the non-micellar solubilization of cholesterol, leading to the gradual dissolution of radiolucent cholesterol gallstones.
*   **Cytoprotection:** In [[Primary Biliary Cholangitis]], it replaces more toxic, hydrophobic endogenous [[bile acids]] in the [[enterohepatic circulation]], protecting cholangiocytes from inflammatory damage and apoptosis.

> [!warning] Diagram Alert
> flowchart showing the enterohepatic circulation of bile acids and the specific sites where Ursodiol inhibits cholesterol synthesis and secretion within the hepatocyte

**3. Pharmacokinetics**

| Parameter | Description |
| :--- | :--- |
| **Absorption** | Readily absorbed from the small intestine (~90%). |
| **Distribution** | Concentrates in the bile and undergoes extensive enterohepatic circulation. |
| **Metabolism** | Hepatic; conjugated with [[glycine]] or taurine to enter the bile. Unabsorbed drug is metabolized by colonic bacteria to lithocholic acid. |
| **Excretion** | Primarily excreted in the feces. |

**4. Clinical Indications**
*   **Cholesterol Gallstones:** Dissolution of small, radiolucent, non-calcified gallstones in patients with a functioning gallbladder who are poor surgical candidates.
*   **Gallstone Prevention:** Prevention of gallstone formation in obese patients undergoing rapid weight loss therapies (e.g., after bariatric surgery).
*   **Primary Biliary Cholangitis (PBC):** First-line therapy to improve liver biochemical markers, delay disease progression, and improve transplant-free survival.

**5. Contraindications**
*   Radiopaque (calcified) gallstones or bile pigment stones.
*   Non-functioning gallbladder.
*   Acute cholecystitis, cholangitis, or biliary obstruction.
*   Gallstone pancreatitis or biliary gastrointestinal fistula.

**6. Adverse Effects**
*   *Gastrointestinal:* [[Acute Diarrhoeal Diseases|Diarrhea]] (most common), nausea, vomiting, dyspepsia.
*   *Dermatological:* Pruritus, rash, alopecia.
*   *Hepatic:* Mild elevation in liver enzymes (rare hepatotoxicity).
*   *Central Nervous System:* Headache, dizziness. 
*   *Musculoskeletal:* Back pain.

**7. Mnemonic for Ursodiol Use**
To easily remember the ideal patient profile and indication for Ursodiol therapy, remember the word **BEAR** (the root *Urso* means bear):
*   **B** - Bile acid derivative
*   **E** - Effective for *Early* / small stones
*   **A** - Avoid in Acute cholecystitis
*   **R** - Radiolucent stones only (must NOT be calcified radiopaque stones)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
