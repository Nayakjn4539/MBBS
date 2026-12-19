---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 131
---

# Bacillus Cereus

### Morphology and General Characteristics
*   **Classification:** Belongs to the group of anthracoid bacilli (aerobic spore-bearing bacilli other than *Bacillus anthracis*) which are ubiquitous in nature and found as environmental saprophytes in soil, water, dust, and air.
*   **Gram Stain:** Exhibits as large [[Bacterial Classification#Gram-Positive Bacilli|Gram-positive bacilli]]. 
*   **Spores:** Sporogenous organism producing central or subterminal non-bulging [[Spores#Bacterial Spores|bacterial spores]].
*   **Motility:** Actively motile with peritrichous flagella.
*   **Capsule:** Generally non-capsulated.

### Clinical Manifestations
*Bacillus cereus* primarily acts as an opportunistic pathogen and is a notorious cause of [[food poisoning]].

#### 1. Food Poisoning
Bacillus cereus food poisoning manifests in two distinct clinical syndromes mediated by different toxins.

**Table 1: Comparison of Emetic and Diarrheal Types of B. cereus Food Poisoning**

| Feature | Emetic Type | Diarrheal Type |
| :--- | :--- | :--- |
| **Incubation Period** | Short (< 6 hours; typically 1-5 hours) | Long (8-16 hours) |
| **Toxin Type** | Cereulide (Emetic toxin) | Heat-labile enterotoxin |
| **Pathogenesis** | Ingestion of **preformed heat-stable toxin** in food | Toxin formed in the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]] after spore ingestion |
| **Mechanism of Action** | Vagal stimulation | Pore formation in [[Absorption of Carbohydrates\|enterocytes]] |
| **Common Food Source** | Fried rice, Chinese food | Poorly cooked meat, vegetables |
| **Major Symptoms** | Nausea and vomiting | Watery diarrhea and abdominal cramps |

*Mnemonic to remember Emetic type:* **"Fried Rice makes you Puke Early"** -> **F**ried rice source, **P**reformed toxin, **P**uke (Vomiting dominant), **E**arly onset (< 6 hours).

#### 2. Opportunistic Infections
*   Due to the production of a tissue-destructive exotoxin, it can cause opportunistic lesions following trauma.
*   Implicated in catheter-related infections, wound infections, and [[Sepsis|septicemia]] in immunocompromised hosts.

> [!warning] Diagram Alert
> Flowchart comparing the pathogenesis of the Emetic vs. Diarrheal syndromes of Bacillus cereus food poisoning, showing preformed toxin ingestion vs in-vivo toxin production

### Laboratory Diagnosis
Because *B. cereus* is a frequent laboratory contaminant, isolation from a single specimen must be interpreted carefully, and repeated isolations or heavy growth are required for confirmation.

#### Specimen Collection
*   Suspected contaminated food, feces, or vomitus.

#### Microscopy
*   Gram-stained smears reveal Gram-positive bacilli with spores.
*   Lacks the typical "bamboo stick" appearance or capsule seen in *Bacillus anthracis*.

#### Culture
*   Grows readily on ordinary media, presenting as $\beta$-hemolytic colonies on blood agar.
*   **Selective Media:**
    *   **MYPA medium**: (Mannitol, Egg Yolk, Polymyxin, Phenol red, Agar).
    *   **PEMBA medium**: (Polymyxin B, Egg Yolk, Mannitol, Bromothymol blue agar).
*   **Colony Features on Selective Media:** The organism ferments [[glucose]] but fails to ferment [[mannitol]], appearing as distinctive colonies. It produces lecithinase, demonstrated by an opaque zone of precipitation around the colonies on egg yolk-containing media.

#### Differentiation from Bacillus anthracis
It is crucial to differentiate the benign *B. cereus* from the highly virulent *Bacillus anthracis*. 

**Table 2: Differentiation between *B. anthracis* and *B. cereus***

| Property / Test | *Bacillus anthracis* | *Bacillus cereus* |
| :--- | :--- | :--- |
| **Motility** | Non-motile | Motile |
| **Capsule** | Present | Absent |
| **Hemolysis on Blood Agar** | Non-hemolytic | $\beta$-hemolytic |
| **Susceptibility to Gamma Phage** | Susceptible | Resistant |
| **String of Pearls Reaction** | Positive | Negative |
| **Penicillin Sensitivity** | Sensitive | Resistant |
| **McFadyean's Reaction**| Positive | Negative |
| **Ascoli's Precipitin Test** | Positive | Negative |
| **Animal Pathogenicity** | Pathogenic (fatal) | Non-pathogenic |

### Treatment and Prevention
*   **Food Poisoning Management:** Disease is usually mild and self-limiting; symptomatic management (hydration) is sufficient, and specific antibiotic therapy is generally not required.
*   **Invasive Infections:** When treatment is indicated for opportunistic infections, the organism is susceptible to [[clindamycin]], [[erythromycin]], [[vancomycin]], [[aminoglycosides]], and tetracycline.
*   **Intrinsic Resistance:** *B. cereus* produces beta-lactamase (penicillinase), rendering it intrinsically resistant to penicillin and other $\beta$-lactam antibiotics. It is also resistant to [[trimethoprim]]. 
*   **Prevention:** Rapid reheating and proper storage of cooked foods (especially rice) prevent the germination of spores and elaboration of the emetic toxin.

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
