---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 875
---

# Mesalazine

### Mesalazine (5-Aminosalicylic Acid / 5-ASA / Mesalamine)

**Mesalazine**, also known as **mesalamine** or **5-aminosalicylic acid** (**[[Sulfasalazine|5-ASA]]**), is a salicylate medication primarily utilized for its local anti-inflammatory effects within the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. It is a foundational treatment for managing specific forms of [[inflammatory bowel disease]].

#### Mechanism of Action and Delivery
*   **Local Anti-inflammatory Effect:** Unlike systemically acting NSAIDs, mesalazine acts locally on the [[intestinal mucosa]] to inhibit inflammation. 
*   **Delivery Challenges & Solutions:** Because unprotected 5-ASA would be rapidly absorbed in the upper gastrointestinal tract, special oral formulations are required to deliver the drug to the lower intestine (colon). 
    *   These preparations rely on **pH-sensitive coatings** or **delayed-release mechanisms**.
    *   Alternatively, the active moiety is linked to another molecule to create a poorly absorbed prodrug. 
*   **Role of Gut Microbiota:** For prodrug formulations, gut bacteria in the colon (specifically utilizing microbial azoreductases) cleave the azo bond of the parent compound to release the active 5-ASA directly at the site of inflammation. 

#### Formulations and Prodrugs
Mesalazine is available in several topical and oral formulations, as well as distinct prodrug derivatives:
*   **Topical Formulations:** Available as a rectal enema or rectal suppository to directly target distal inflammation. 
*   **Sulfasalazine (Salicylazosulfapyridine):** A prodrug consisting of mesalazine covalently linked to sulfapyridine.
*   **[[Balsalazide]]:** A prodrug containing mesalazine linked to the carrier molecule 4-aminobenzoyl-β-alanine.
*   **[[Olsalazine]]:** A prodrug consisting of two molecules of 5-ASA linked together, which is cleaved in the colon.

#### Clinical Indications
*   **Inflammatory Bowel Disease (IBD):**
    *   **[[Ulcerative colitis]]:** Oral delayed-release formulations are highly efficacious.
    *   **[[Proctitis]] and Proctosigmoiditis:** Managed effectively with rectal enema (for mild-to-moderate cases) or rectal suppository (for active ulcerative proctitis).
*   **Rheumatological Disorders:** Certain derivatives, specifically **sulfasalazine** and **olsalazine**, are also indicated for the treatment of **[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]** and **[[ankylosing spondylitis]]**.

#### Metabolism and Inactivation
*   Once released in the colon, the active 5-ASA can be inactivated by bacterial arylamine N-acetyltransferases. 
*   The activity of these bacterial enzymes varies significantly among individuals (up to a 10-fold range), which can lead to substantial interindividual variability in drug metabolism and clinical efficacy.

#### Adverse Effects
Mesalazine formulations are generally well tolerated, but patients may experience side effects ranging from mild to severe:
*   **Common Side Effects:** Headache, dyspepsia, and skin rash.
*   **Drug-Specific Side Effects:** [[Acute Diarrhoeal Diseases|Diarrhea]] is particularly common with the use of **olsalazine**, occurring in 10% to 20% of patients.
*   **Renal Toxicity:** Though rare, mesalazine has been associated with **[[Glomerulonephritis#Interstitial Nephritis|interstitial nephritis]]**. Routine monitoring of [[Renal Function Tests|renal function]] is mandatory for all patients receiving these medications.
*   **Rare but Serious Events:** [[Acute Pancreatitis|Pancreatitis]], [[pericarditis]], and pleuritis are less common but potentially severe adverse events that clinicians must consider.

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
