---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 609
---

# Bacterial Keratitis

### Etiology and Risk Factors

Bacterial keratitis is a rapidly progressive and potentially sight-threatening infection of the cornea. 
*   The most prominent bacterial etiologic agent is *[[Pseudomonas aeruginosa]]*, an obligate aerobic, non-fermenting gram-negative bacillus. 
*   Infections typically manifest as severe corneal ulcers and are classically associated with contact lens wearers. 
*   Other major risk factors include direct [[eye trauma]], which provides a portal of entry for opportunistic environmental pathogens.

### Pathogenesis

The pathogenesis of *Pseudomonas aeruginosa* in ocular infections relies heavily on its ability to evade host defenses and produce tissue-destructive enzymes:
*   **Colonization and Attachment:** The initial step requires the bacteria to adhere to the traumatized corneal epithelium, a process mediated by surface appendages like pili and fimbriae. 
*   **Tissue Invasion and Damage:** Once attached, the organism secretes an array of diffusible toxins via a type II secretion system. 
    *   **Exotoxin A:** Inhibits host protein synthesis, leading to localized cell death.
    *   **Proteases and Elastases:** Degrade host structural proteins, facilitating deep tissue invasion and rapid corneal melting. 
    *   **[[Phospholipases]] and Hemolysins:** Destroy cell membranes.
*   **Complications:** Unchecked, the localized keratitis can rapidly progress to invasive endophthalmitis (infection of the inner eye cavities).

> [!warning] Diagram Alert
> Flowchart detailing the pathogenesis of Pseudomonas aeruginosa keratitis, from contact lens micro-trauma to toxin-mediated corneal ulceration and progression to endophthalmitis

### Laboratory Diagnosis

Accurate microbiological identification is critical to tailor antimicrobial therapy and prevent permanent vision loss.
*   **Specimen Collection:** The preferred specimens are corneal scrapings and conjunctival swabs taken directly from the active margins of the ulcer. 
*   **Direct Microscopy:** A Gram stain of the specimen typically reveals numerous pus cells (neutrophils) and slender [[Bacterial Classification#Gram-Negative Bacilli|gram-negative bacilli]].
*   **Culture Characteristics:** 
    *   The organism is non-fastidious and grows readily as an obligate aerobe at 37°C.
    *   **Blood agar:** Produces beta-hemolytic, grey, moist colonies.
    *   **MacConkey agar:** Yields pale, non-lactose fermenting (NLF) colonies.
    *   **Nutrient agar:** Characterized by the production of diffusible pigments, most notably the blue-green pyocyanin or the fluorescent greenish-yellow fluorescin.
    *   **Odor:** Cultures often emit a characteristic sweet, fruity odor.
*   **Biochemical Identification:** The organism is strongly oxidase positive and catalase positive.

### Treatment

Because *Pseudomonas aeruginosa* is intrinsically resistant to many common antimicrobial agents, therapy must be aggressive and targeted.
*   **Topical and Systemic Antibiotics:** Treatment often requires a combination of bactericidal drugs.
    *   **[[Fluroquinolones|Fluoroquinolones]]:** [[Ciprofloxacin]] and [[levofloxacin]] are highly effective and frequently used as first-line topical agents.
    *   **[[Aminoglycosides]]:** [[Tobramycin]], [[gentamicin]], and [[amikacin]] provide excellent anti-pseudomonal coverage.
    *   **Antipseudomonal Beta-Lactams:** Ceftazidime (a third-generation cephalosporin), cefepime, [[piperacillin]], and carbapenems (like [[imipenem]] or [[meropenem]]) are used for severe or systemic involvement.

### Differential Diagnosis: Keratitis in Contact Lens Wearers

Because contact lens wearers are susceptible to multiple distinct pathogens, it is vital to differentiate *Pseudomonas aeruginosa* keratitis from parasitic, fungal, and viral etiologies.

| Pathogen Category | Causative Agent | Key Clinical & Laboratory Features |
| :--- | :--- | :--- |
| **Bacterial** | *Pseudomonas aeruginosa* | Rapidly progressive corneal ulcers; Gram stain shows gram-negative bacilli; culture yields blue-green pyocyanin pigment and fruity odor. |
| **Parasitic** | *Acanthamoeba species* | Causes granulomatous amoebic encephalitis and keratitis; wet mount of corneal scrapings shows cysts with a wrinkled ectocyst and trophozoites with spine-like acanthopodia; grown on non-nutrient agar enriched with *E. coli*. |
| **Fungal** | *Fusarium species* | Soil saprophyte causing keratitis and [[onychomycosis]]; microscopy reveals hyaline septate hyphae; culture shows sickle-shaped macroconidia. |
| **Viral** | *[[Herpes simplex virus]]* | Causes keratoconjunctivitis; frequently presents as a dendritic ulcer; [[Tzanck smear]] reveals multinucleated giant cells. |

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
