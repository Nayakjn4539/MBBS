---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 874
---

# Sulfasalazine for infectious diarrhoea

### Clinical Clarification: [[Sulfasalazine]] in Diarrhoeal Diseases

**Core Concept**: Sulfasalazine is **not** an antimicrobial agent used to treat infectious diarrhoea. It is a disease-modifying anti-inflammatory drug reserved specifically for the management of chronic [[inflammatory bowel disease]] (IBD), primarily [[ulcerative colitis]], which presents with bloody diarrhoea due to autoimmune inflammation. 

If a patient presents with acute infectious diarrhoea, sulfasalazine is ineffective and contraindicated. Such cases require appropriate antimicrobial agents and hydration therapy. 

---

### Sulfasalazine 

#### Mechanism of Action
*   **Prodrug Formulation**: Sulfasalazine is an oral prodrug consisting of 5-aminosalicylic acid (5-ASA, the active anti-inflammatory moiety) linked covalently to a carrier molecule, sulfapyridine, via an azo bond.
*   **Targeted Delivery**: The azo linkage prevents the drug from being prematurely absorbed in the stomach and small intestine. 
*   **Bacterial Activation**: Upon reaching the colon, normal gut microbiota possessing azoreductase enzymes split the drug into its two components:
    1.  **5-aminosalicylic acid (mesalamine)**: Remains in the gut lumen to exert powerful **local anti-inflammatory effects** on the colonic mucosa (inhibiting inflammatory mediators like prostaglandins and leukotrienes).
    2.  **Sulfapyridine**: Acts solely as a transport carrier. It is absorbed systemically and is responsible for the majority of the drug's toxicities.

> [!warning] Diagram Alert
> Flowchart showing the oral ingestion of Sulfasalazine, its transit to the colon, cleavage by bacterial azoreductases, and the separation into locally active 5-ASA and systemically absorbed Sulfapyridine

#### Pharmacokinetics
*   **Absorption**: Intact sulfasalazine is poorly absorbed from the gastrointestinal tract. 
*   **Systemic Exposure**: While 5-aminosalicylic acid acts topically in the colon, the sulfapyridine component undergoes significant systemic absorption (60% to 80%).
*   **Metabolism**: Absorbed sulfapyridine undergoes hepatic acetylation. Patients who are genetic "slow acetylators" are at a significantly higher risk of systemic toxicity.

#### Therapeutic Uses
*   **Ulcerative Colitis (UC)**: The absolute mainstay and first-line treatment for inducing and maintaining remission in mild-to-moderate UC.
*   **[[Crohn's Disease]] (CD)**: Use is limited due to a general lack of efficacy, as the drug requires colonic bacteria for activation, missing the small intestinal inflammation common in CD.
*   **Rheumatological Conditions**: Widely used as a traditional disease-modifying antirheumatic drug (DMARD) in [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] and [[ankylosing spondylitis]].

#### Adverse Effects
Most adverse effects are linked to the systemic absorption of the sulfapyridine metabolite:
*   *Gastrointestinal*: Nausea, vomiting, and dyspepsia.
*   *Hematological*: Bone marrow depression, agranulocytosis, and hemolytic anemia (especially in patients with [[glucose-6-phosphate dehydrogenase deficiency]]).
*   *Hypersensitivity*: Skin rashes, pruritus, and rarely [[Stevens-Johnson syndrome]].
*   *Reproductive*: Reversible oligospermia in males.

> **Mnemonic to remember Sulfasalazine pharmacology:**
> **S-U-L-F-A**
> **S**plit by colonic bacteria (azoreductase)
> **U**lcerative colitis (main indication, not infectious diarrhoea)
> **L**ocal anti-inflammatory action via 5-aminosalicylic acid
> **F**lora-dependent activation
> **A**dverse effects arise from absorbed sulfapyridine

---

### Actual Pharmacotherapy for Infectious Diarrhoea

Since sulfasalazine is strictly for inflammatory bowel conditions, acute infectious diarrhoea is managed with appropriate rehydration and targeted antimicrobial therapy based on the suspected or proven pathogen.

#### Common Antimicrobials for Infectious Diarrhoea

| Pathogen/Condition | First-Line Antimicrobial Therapy | Alternative Agents |
| :--- | :--- | :--- |
| **Invasive Bacterial Diarrhoea** (*Shigella*, *Salmonella*, *E. coli*) | [[Ciprofloxacin]] (or other fluoroquinolones) | [[Antibacterials that Inhibit Cell Wall Synthesis\|Ceftriaxone]], [[Azithromycin]], [[Cotrimoxazole]] |
| **[[Campylobacter jejuni]]** | Ciprofloxacin | [[Erythromycin]], Azithromycin |
| **[[Clostridium difficile]]** (Pseudomembranous colitis) | Oral [[Vancomycin]] or Fidaxomicin | Intravenous [[Metronidazole]] (in fulminant cases) |
| **Protozoal Infections** (*Entamoeba histolytica*, *Giardia lamblia*) | Metronidazole or [[Tinidazole]] | [[Nitazoxanide]], [[Secnidazole]] |
| **Traveller's Diarrhoea** (Empiric treatment) | Rifaximin (minimally absorbed oral antibiotic) | Ciprofloxacin |

#### Key Principles in Infectious Diarrhoea Management
1.  **Rehydration**: The cornerstone of therapy is oral rehydration salts (ORS) or intravenous fluids to prevent dehydration.
2.  **Antimotility Agents**: Drugs like [[loperamide]] or [[diphenoxylate]] should be avoided or used with extreme caution in invasive bacterial diarrhoea or inflammatory bowel disease due to the risk of precipitating toxic megacolon and systemic spread of the pathogen.
3.  **Probiotics**: May be used as an adjunct to restore the normal gut microbiota following infectious insults or antibiotic therapy.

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
