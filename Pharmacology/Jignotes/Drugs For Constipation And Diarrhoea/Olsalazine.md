---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 877
---

# Olsalazine

Olsalazine is a local anti-inflammatory agent classified under the aminosalicylates (a derivative of mesalamine). It is primarily utilized in the pharmacological management of [[inflammatory bowel disease]] and belongs to a group of oral formulations designed to specifically target the lower intestinal tract. 

#### Chemistry and Pharmacokinetics
*   **Prodrug Formulation:** Olsalazine is formulated as a poorly absorbed parent compound to bypass absorption in the upper [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 
*   **Structural Linkage:** The chemical structure features a diazo linkage (an azo bond) that links two molecules of 5-aminosalicylic acid ([[Sulfasalazine|5-ASA]]) together.
*   **Site of Activation:** The drug travels intact until it reaches the colon.
*   **Bacterial Cleavage:** Once in the lower intestine, the resident colonic bacteria cleave the diazo linkage, liberating the active therapeutic moiety, mesalamine (5-aminosalicylic acid).

> [!warning] Diagram Alert
> Flowchart showing the chemical structure of Olsalazine traveling through the upper GI tract and undergoing bacterial cleavage of its diazo linkage in the colon to release two active molecules of 5-ASA

#### Mechanism of Action
Once the diazo linkage is cleaved in the colon, the free mesalamine (5-ASA) exerts a direct, topical anti-inflammatory effect on the mucosal lining of the lower intestine. Unlike systemic immunosuppressants, its primary action is local cytoprotection and reduction of mucosal inflammation within the targeted bowel segments.

#### Clinical Indications
Olsalazine is utilized in the management of autoimmune and inflammatory conditions:
1.  **Inflammatory bowel disease (IBD):** It is highly efficacious in the treatment of IBD, specifically [[ulcerative colitis]] and related manifestations like ulcerative proctitis.
2.  **Rheumatological Conditions:** Like its related compound sulfasalazine, olsalazine has also been used in the treatment of systemic inflammatory joint conditions such as:
    *   [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]
    *   [[Ankylosing spondylitis]]

#### Comparison with Other Mesalamine Derivatives
Olsalazine was developed to circumvent the toxicities associated with older mesalamine derivatives.

| Drug Name | Active Moiety | Carrier Molecule / Linkage | Clinical Benefit |
| :--- | :--- | :--- | :--- |
| **Sulfasalazine** | Mesalamine (5-ASA) | Covalently linked to sulfapyridine via diazo bond | Effective but carries risk of adverse effects due to the systemic absorption of the sulfapyridine moiety. |
| **Olsalazine** | Mesalamine (5-ASA) | Linked to another molecule of 5-ASA via diazo bond | Eliminates the need for a sulfonamide carrier, reducing sulfa-related adverse reactions. |
| **[[Balsalazide]]** | Mesalamine (5-ASA) | Linked to the carrier molecule 4-aminobenzoyl-β-alanine | Delivers 5-ASA directly to the colon without sulfa toxicity. |

#### Mnemonic for Olsalazine 
To remember the unique structure and function of Olsalazine:
**"Olsalazine is O-L-S"**
*   **O**nly 
*   **L**ocal 
*   **S**alicylate (Cleaves into two 5-ASAs in the colon without a toxic carrier)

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
