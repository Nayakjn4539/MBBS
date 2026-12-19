---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 858
---

# Pathophysiology of Diarrhoea

#### Core Mechanisms
The clinical manifestation of diarrhoeaâ€”frequent, watery stoolsâ€”results from a disruption in the normal balance of absorption and secretion in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 

*   **Impaired Absorption**: [[Streptococcus pyogenes#Toxins|Toxins]] secreted by pathogens inhibit the normal physiological ability of [[Absorption of Carbohydrates|enterocytes]] to absorb sodium chloride and water from the gut lumen.
*   **Active Fluid Secretion**: Enterotoxins actively stimulate fluid secretion into the intestinal lumen. This toxin-induced fluid movement seen in secretory diarrhoeas is potentially mediated by endogenous [[prostaglandins]].
*   **Mucosal Inflammation**: Direct infection of the gut wall by bacteria and viruses induces massive mucosal inflammation. This damage leads to the release of inflammatory exudates and further severe luminal fluid loss.
*   **Increased Peristalsis**: The massive accumulation of unabsorbed and actively secreted luminal fluid significantly distends the bowel wall. This mechanical stretch stimulates [[peristalsis]] and drastically reduces intestinal transit time, preventing any further fluid reabsorption.
*   **Fluid Characteristics**: The resulting diarrhoeal fluids lost during this process are typically isotonic with plasma, having an osmolarity of approximately 290 mOsm/L.

> [!warning] Diagram Alert
> Flowchart illustrating the pathophysiology of diarrhoea starting from toxin exposure/inflammation, leading to impaired enterocyte absorption, active fluid secretion, luminal fluid accumulation, and increased peristalsis.

#### Microbial Etiologies
Infectious agents are a primary trigger for the pathophysiological cascades mentioned above. The common causative pathogens include:

1.  **Viral Agents**: [[Acute Diarrhoeal Diseases|Rotavirus]], Astrovirus, [[Adenovirus]], Coronavirus, Enterovirus.
2.  **Bacterial Agents**: [[Escherichia coli]], [[Enteric Fever|Salmonella]], [[Shigella]], [[Vibrio cholerae]], [[Campylobacter jejuni]].
3.  **Protozoal Agents**: [[Entamoeba histolytica]], [[Giardia lamblia]].

#### Drug-Induced Diarrhoea
Several pharmacological agents can alter bowel motility, disrupt normal flora, or change fluid balance, resulting in iatrogenic diarrhoea. 

**Mnemonic to remember drugs causing diarrhoea:**
***"MAC DEL CAP"***

*   **M** - Magnesium sulphate (oral osmotic effects)
*   **A** - [[Ampicillin]] (disrupts normal flora), Anticholinesterase agents (increase motility), Anticancer drugs (mucosal damage)
*   **C** - Colchicine, [[Cisapride]] (prokinetic effects)
*   **D** - [[Digitalis]]
*   **E** - [[Erythromycin]] (motilin receptor agonist), [[Emetine]]
*   **L** - [[Lithium]]
*   **C** - (Covered under Colchicine/Cisapride)
*   **A** - (Covered under Ampicillin)
*   **P** - Prostaglandins and their analogs (increase motility and secretion)

**Specific Mechanism of Irinotecan-Induced Diarrhoea:**
[[Irinotecan]], a chemotherapeutic agent, causes severe, dose-limiting diarrhoea through a unique mechanism involving the gut microbiome. The drug is metabolized into inactive SN-38 glucuronide in the liver and excreted into the bile via enterohepatic recycling. Once in the intestine, bacterial Î²-glucuronidases cleave the glucuronide moiety, releasing the highly toxic active metabolite SN-38 directly into the intestinal lumen, driving severe mucosal damage and diarrhoea.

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
