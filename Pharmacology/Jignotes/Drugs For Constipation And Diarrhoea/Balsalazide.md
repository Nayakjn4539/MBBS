---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 876
---

# Balsalazide

#### Overview
Balsalazide is an oral aminosalicylate prodrug specifically designed for the localized treatment of [[inflammatory bowel disease]] (IBD), particularly [[ulcerative colitis]]. It belongs to a class of mesalamine derivatives formulated to bypass the upper [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and deliver active anti-inflammatory medication directly to the colon.

#### Chemistry and Formulation
*   **Composition:** Balsalazide contains the active drug mesalamine (also known as 5-aminosalicylic acid or [[Sulfasalazine|5-ASA]]) covalently linked to an inert carrier molecule called 4-aminobenzoyl-β-alanine.
*   **Chemical Linkage:** The linkage is formed via an azo bond (-N=N-). 

> [!warning] Diagram Alert
> Flowchart illustrating the chemical cleavage of the azo bond in Balsalazide by colonic bacterial azoreductases to release active 5-ASA and the inert carrier 4-aminobenzoyl-beta-alanine

#### Mechanism of Action
1.  **Delayed Release Mechanism:** Due to the azo linkage, balsalazide is poorly absorbed in the stomach and small intestine. It passes largely intact through the upper gastrointestinal tract.
2.  **Bacterial Activation:** Upon reaching the colon, resident colonic bacteria possessing bacterial azoreductases (enzymes) cleave the azo bond.
3.  **Local Anti-inflammatory Effect:** This cleavage releases high concentrations of the active 5-ASA directly at the site of inflammation (the colonic mucosa). 
4.  **Cellular Action:** The localized 5-ASA exerts its effects by inhibiting local prostaglandin synthesis and leukotriene synthesis (via cyclooxygenase and lipoxygenase pathways), thereby reducing mucosal inflammation. 

#### Pharmacokinetics
| Parameter | Description |
| :--- | :--- |
| **Absorption** | Poorly absorbed as the intact parent compound in the upper GI tract; ensures maximal delivery to the large intestine. |
| **Metabolism** | Cleaved by [[colonic bacterial flora]] into active 5-ASA and inert 4-aminobenzoyl-β-alanine. The absorbed portion of 5-ASA undergoes hepatic N-acetylation. |
| **Excretion** | The unabsorbed active drug acts locally and is eventually eliminated in the feces. Any absorbed and acetylated metabolites are primarily excreted via the kidneys. |

#### Clinical Uses
*   **Active Ulcerative Colitis:** Used in the treatment of mild-to-moderate active ulcerative proctitis, proctosigmoiditis, and extensive ulcerative colitis.
*   **Maintenance Therapy:** Efficacious in maintaining remission in patients with ulcerative colitis.
*   *Note:* It is generally not as effective for [[Crohn's disease]] involving the small intestine since the drug relies on colonic bacteria for activation.

#### Advantages Over Other Aminosalicylates
*   Unlike unbound mesalamine, which can be absorbed prematurely in the jejunum and ileum, the prodrug design of balsalazide ensures highly targeted delivery to the large intestine.
*   Unlike sulfasalazine (another azo-prodrug which uses a sulfapyridine carrier), balsalazide's carrier molecule (4-aminobenzoyl-β-alanine) is generally well-tolerated and devoid of the systemic sulfonamide-related adverse effects (like allergic reactions and bone marrow suppression) commonly seen with sulfasalazine.

#### Adverse Effects
Generally well-tolerated because of its local action, but potential adverse effects can include:
*   **Gastrointestinal:** Abdominal pain, nausea, and diarrhea.
*   **Systemic (Rare):** Headache, fatigue, and rarely hypersensitivity reactions.
*   **Renal (Class effect):** Though rare with targeted agents, all aminosalicylates have a potential risk for [[Glomerulonephritis#Interstitial Nephritis|interstitial nephritis]] with long-term use.

#### Mnemonic for Balsalazide
**B.A.L.S.A.L.A.Z.I.D.E.**
*   **B**acteria in colon
*   **A**ctivate the drug via
*   **L**ocal 
*   **S**plitting of
*   **A**zo bond,
*   **L**iberating
*   **A**ctive 5-ASA with
*   **Z**ero / minimal systemic side effects (compared to sulfasalazine)
*   **I**ntestine (lower) targeted
*   **D**elivered exactly where needed for
*   **E**nteric inflammation (Ulcerative Colitis)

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
