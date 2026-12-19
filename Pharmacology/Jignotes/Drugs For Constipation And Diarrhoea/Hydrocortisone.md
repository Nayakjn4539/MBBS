---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 879
---

# Hydrocortisone

### Overview of Hydrocortisone in Gastrointestinal Disorders

Hydrocortisone is a short-acting glucocorticoid hormone that plays a crucial role in the management of gastrointestinal disorders characterized by severe inflammation. While it is not a conventional antidiarrheal drug (like [[loperamide]]) or a laxative, it is extensively used to treat the underlying inflammatory pathophysiology in conditions like [[inflammatory bowel disease]] (IBD) that manifest with chronic, debilitating [[diarrhoea]].

### Mechanism of Action

Hydrocortisone exerts profound anti-inflammatory and immunosuppressive effects on the gut mucosa. It acts through intracellular glucocorticoid receptors to alter gene transcription. 

*   **Inhibition of Inflammatory Mediators:** It induces the synthesis of annexin 1 (lipocortin), which subsequently inhibits the enzyme phospholipase A2. 
*   **Arachidonic Acid Suppression:** By blocking phospholipase A2, it prevents the release of [[arachidonic acid]] and inhibits the downstream synthesis of pro-inflammatory [[prostaglandins]] and [[leukotrienes]].
*   **Reduced Mucosal Inflammation:** This leads to decreased capillary permeability, reduced leukocyte chemotaxis, and suppression of local immune responses in the bowel wall. 
*   **Resolution of Diarrhoea:** By healing the inflamed, weeping [[intestinal mucosa]], the bowel's ability to absorb water and electrolytes is restored, thereby alleviating diarrhoea.

> [!warning] Diagram Alert
> Flowchart showing the cellular mechanism of hydrocortisone inhibiting phospholipase A2 and halting the arachidonic acid cascade to reduce bowel inflammation and diarrhoea

### Therapeutic Uses in GI Disorders

Hydrocortisone is primarily indicated for controlling acute flare-ups of lower gastrointestinal inflammation.

*   **[[Ulcerative Colitis]]:** Used specifically for mild-to-moderate ulcerative proctitis and left-sided colitis. It is highly effective in reducing the bloody, mucoid diarrhoea typical of this condition.
*   **[[Crohn's Disease]]:** Systemic corticosteroids are used to induce remission in moderate-to-severe exacerbations.
*   **Radiation Proctitis:** Can be used to reduce rectal inflammation and tenesmus following pelvic radiation.

### Routes of Administration for Bowel Disease

Depending on the severity and anatomic extent of the bowel inflammation, different formulations of hydrocortisone are utilized to optimize mucosal exposure while minimizing systemic absorption.

| Route | Formulation | Indication | Clinical Advantage |
| :--- | :--- | :--- | :--- |
| **Topical (Rectal)** | Retention enema, rectal foam, or suppository | Distal ulcerative colitis, ulcerative proctitis | Delivers the drug directly to the inflamed rectal mucosa and distal colon; reduces systemic absorption and toxicity. |
| **Intravenous (IV)** | Injection/Infusion | Severe, fulminant inflammatory bowel disease | Rapid onset of action for hospitalized patients requiring immediate suppression of systemic and bowel inflammation. |
| **Oral** | Tablets | Step-down therapy after IV control | Allows for gradual tapering of the corticosteroid dose to prevent [[adrenal insufficiency]]. |

### Adverse Effects

When used topically (as a retention enema), systemic absorption is lower, but prolonged use or systemic administration (IV/oral) can lead to classic glucocorticoid side effects. 

*   **Gastrointestinal:** Can cause or exacerbate peptic ulceration, necessitating caution or co-administration with [[proton pump inhibitors]].
*   **Metabolic/Endocrine:** [[Diabetes Mellitus\|Hyperglycemia]] (glucose intolerance), fluid retention, hypokalemia, and secondary [[Cushing Syndrome|Cushing's syndrome]].
*   **Immunological:** General [[immunosuppression]] leading to increased susceptibility to infections.
*   **Musculoskeletal:** Long-term use contributes to [[osteoporosis]] and [[Muscular Dystrophy|myopathy]].
*   **Psychiatric:** Mood changes, insomnia, and psychosis.

### Clinical Pearls and Precautions

1.  **Infectious Diarrhoea Exclusion:** Hydrocortisone must **never** be used for infectious diarrhoea (e.g., caused by *[[Clostridium difficile]]* or invasive bacteria), as its immunosuppressive nature can lead to fatal systemic sepsis. 
2.  **Tapering:** Systemic therapy must be tapered gradually rather than stopped abruptly to prevent acute adrenal insufficiency due to hypothalamic-pituitary-adrenal axis suppression.
3.  **Maintenance:** Corticosteroids are used for *induction* of remission, not for long-term maintenance, due to their profound adverse effect profile. 

### Mnemonic for Hydrocortisone in IBD

Remember the acronym **CORT**:
*   **C**olitis and Crohn's disease exacerbations
*   **O**ral, IV, or **R**ectal (enema/foam) routes
*   **R**educes inflammation (blocks Phospholipase A2)
*   **T**aper slowly to prevent adrenal crisis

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
