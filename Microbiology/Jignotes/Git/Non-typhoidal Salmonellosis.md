---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 510
---

# Non-typhoidal Salmonellosis

### Etiology and Classification
Non-typhoidal salmonellae (NTS) belong to the family Enterobacteriaceae and encompass all pathogenic Salmonella serotypes excluding the strictly human pathogens that cause [[enteric fever]] (*Salmonella* Typhi and *Salmonella* Paratyphi A, B, and C). 
*   **Most Common Serotypes:** Salmonella Typhimurium and Salmonella Enteritidis account for the majority of human infections.
*   **Other Notable Serotypes:** Salmonella Newport, Salmonella Javiana, Salmonella Heidelberg, Salmonella Choleraesuis, and Salmonella Dublin.

### Epidemiology and Transmission
Unlike typhoidal strains, non-typhoidal salmonellae are primarily intestinal parasites of a broad range of vertebrates.
*   **Reservoirs:** Wide variety of domestic and wild animals, including poultry, pigs, cattle, birds, insects, and reptiles (such as pet turtles).
*   **Mode of Transmission:** 
    *   Primarily acquired via the fecal-oral route.
    *   Ingestion of contaminated food (especially undercooked meat, poultry, and eggs) or contaminated water.
    *   Direct contact with infected animals, including household pets.

### Pathogenesis
The probability of infection depends on the infectious dose and the strength of the [[Listeriosis#Host Immune Response|host immune response]]. 
*   **Intestinal Invasion:** Following ingestion, the organisms attach to and invade the [[Simple diffusion|epithelial cells]] of the small intestine.
*   **Intracellular Survival:** They act as facultative intracellular parasites, capable of surviving and multiplying within phagocytic cells such as [[macrophages]]. 
*   **Systemic Dissemination:** In cases involving immunocompromised hosts (e.g., HIV-infected individuals), the organisms can escape the local immune response, leading to high-grade bacteremia and the establishment of disseminated foci in distant organs.

> [!warning] Diagram Alert
> Flowchart illustrating Salmonella ingestion, invasion of intestinal epithelial cells, survival in macrophages, and subsequent hematogenous dissemination

### Clinical Manifestations
NTS infections generally present in one of two major clinical forms: gastroenteritis and [[Sepsis|septicemia]].

#### 1. Salmonella Gastroenteritis (Food Poisoning)
This is a localized infection and the most common presentation of NTS.
*   **Incubation Period:** Usually short, occurring within 24 to 48 hours after ingestion of contaminated food.
*   **Symptoms:** Characterized by nausea, vomiting, abdominal cramping, and [[Epidemiology & control of acute diarrheal disease|diarrhea]] (which is usually nonbloody). [[Fever]] is also a common finding.
*   **Course:** The disease is generally self-limiting in healthy individuals, subsiding in 2 to 4 days (or up to 72 hours).
*   **Carrier State:** Convalescent carriage of the organisms in the stool may persist for a month or more following clinical recovery.

#### 2. Salmonella Septicemia
Certain NTS serotypes, most notably Salmonella Choleraesuis, are highly prone to causing bloodstream infections rather than localized gastrointestinal disease. 
*   **Presentation:** It presents as a fulminating blood infection associated with sustained bacteremia.
*   **Focal Suppurative Lesions:** The organisms can seed various distant organs, leading to extra-intestinal complications:
    *   Infections Of Bone
    *   [[Pneumonia]] (deep lung abscesses)
    *   [[Infective Endocarditis|Endocarditis]]
    *   [[Septic arthritis]]
    *   [[Acute Bacterial Meningitis|Meningitis]]
*   **Vascular Seeding:** In older patients, NTS bacteremia has a strong tendency to seed pre-existing atherosclerotic plaques, leading to sustained vascular infections.

**Mnemonic for Complications of Salmonella Septicemia:**
**BLOOD**
*   **B**one infections (Osteomyelitis)
*   **L**ung infections (Pneumonia)
*   **O**bstructive vascular seeding (Atherosclerotic plaques)
*   **O**rgan abscesses (liver/spleen)
*   **D**ura mater inflammation (Meningitis)

### Comparison of NTS Clinical Syndromes

| Feature | Salmonella Gastroenteritis | Salmonella Septicemia |
| :--- | :--- | :--- |
| **Most common agents** | *S.* Typhimurium, *S.* Enteritidis | *S.* Choleraesuis |
| **Incubation Period** | < 24 to 48 hours | Variable |
| **Primary Symptoms** | Nausea, vomiting, watery diarrhea, cramps | High fever, focal organ symptoms |
| **Blood Culture** | Usually negative | Usually positive |
| **Antibiotic Therapy** | Contraindicated in uncomplicated cases | Absolutely required |

### Laboratory Diagnosis
*   **Specimen Collection:** Feces and suspected food materials are ideal for gastroenteritis. Methods for detection of bacteraemia or pus from suppurative lesions should be collected in cases of septicemia.
*   **Culture Media:** 
    *   **Selective media:** MacConkey agar, Deoxycholate citrate agar (DCA), Xylose lysine deoxycholate agar (XLD).
    *   **Enrichment broths:** Selenite F broth or tetrathionate broth are used to increase the yield from stool samples.
*   **Colony Morphology:** NTS form colorless, non-lactose fermenting colonies on MacConkey agar. 
*   **Biochemical Identification:** Typically motile, catalase positive, oxidase negative, and produce hydrogen sulfide (H₂S).

### Treatment and Prevention

#### Management
*   **Uncomplicated Gastroenteritis:** 
    *   Treatment is primarily symptomatic, focusing on fluid and electrolyte replacement.
    *   *Important:* Antibiotics should *not* be used in uncomplicated, non-invasive [[salmonellosis]] because they do not hasten clinical recovery and actually increase the duration of fecal shedding of the bacilli.
*   **Invasive Disease / Septicemia:** 
    *   Requires prompt antibiotic therapy. 
    *   [[Chloramphenicol]], third-generation cephalosporins (e.g., ceftriaxone), or [[Fluroquinolones|fluoroquinolones]] (e.g., [[ciprofloxacin]]) are utilized based on antimicrobial susceptibility testing.

#### Prevention
*   **Food Safety:** Prevention relies heavily on the proper cooking of food (especially meat and poultry) and preventing the cross-contamination of food products.
*   **Animal Control:** Control of natural infection in domestic animals and strict hygiene when handling pets (like reptiles).
*   *Note:* There is no effective vaccine available for non-typhoidal salmonellosis (unlike the vaccines available for [[typhoid fever]]).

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
