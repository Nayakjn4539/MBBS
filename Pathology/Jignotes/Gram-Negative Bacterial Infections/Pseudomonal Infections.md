---
status: pending
tags: []
subject: Pathology
topic: Gram-Negative Bacterial Infections
up: 282
---

# Pseudomonal Infections

[[Pseudomonas aeruginosa]] is a highly virulent, motile Gram-negative bacteria responsible for a wide spectrum of acute suppurative and opportunistic infections. It is notorious for causing severe, destructive lesions, particularly in individuals with altered immune defenses or underlying structural organ diseases such as [[cystic fibrosis]]. 

#### 1. Respiratory System Involvement
Pseudomonas is a classic etiologic agent for aggressive pulmonary infections, typically presenting as bronchopneumonia.

*   **Pneumonia Characteristics:** 
    *   **Distribution:** Inflammatory consolidation is usually patchy and more heavily affects the basal areas of the lungs, as secretions tend to gravitate to the lower lobes.
    *   **Sputum Morphology:** A hallmark clinical sign of a Pseudomonas infection in the respiratory tract is the expectoration of characteristic green, purulent sputum.
*   **Complication of Cystic Fibrosis:** 
    *   In patients who succumb to cystic fibrosis, Pseudomonas aeruginosa is a major pathogen. 
    *   **Gross Pathology:** The pulmonary parenchyma is typically consolidated by a combination of dense secretions and overt pneumonia.
    *   **Coloration:** The infected lung tissue classically exhibits a distinct green color directly associated with the Pseudomonas infection. 
    *   **Airway Changes:** Extensive mucus plugging and marked dilation of the tracheobronchial tree ([[bronchiectasis]]) are concurrently present.

#### 2. Systemic and Endocrine Complications
*   **Waterhouse-Friderichsen Syndrome:** Overwhelming systemic bacterial infection (sepsis) by Pseudomonas can precipitate this uncommon but catastrophic syndrome.
    *   **Pathogenesis:** The overwhelming infection induces rapidly progressing [[Postural Hypotension|hypotension]], [[shock]], and disseminated intravascular coagulation (DIC).
    *   **Morphology:** It is characterized by massive, bilateral adrenal haemorrhage, effectively converting the [[Adrenal Glands - Anatomy and Physiology|adrenal glands]] into sacs of blood and leading to acute adrenocortical insufficiency.

#### 3. Hepatobiliary and Gastrointestinal Tract Infections
Pseudomonas is frequently implicated in severe intra-abdominal infections and localized suppurative necrosis.
*   **Pyogenic Liver Abscess:** Pseudomonas species are among the primary Gram-negative bacteria responsible for hepatic abscesses. 
    *   **Pathogenesis:** Bacteria reach the liver either through vascular seeding (e.g., via portal blood from intra-abdominal infections like appendicitis or diverticulitis) or via ascending infection in the biliary tract.
*   **Other GI Infections:** The organism can cause primary acute inflammation such as appendicitis, cholecystitis, and generalized [[peritonitis]].

#### 4. Miscellaneous Acute Infections
Pseudomonas aeruginosa can invade virtually any tissue, causing acute purulent inflammation. Common manifestations include:
*   **Skin and Soft Tissue:** [[Furuncles]] and localized [[abscesses]].
*   **Otolaryngology (ENT):** [[Otitis media]] and tonsillitis.
*   **Musculoskeletal:** Acute osteomyelitis.
*   **Central Nervous System:** Purulent meningitis.
*   **Genitourinary:** [[Salpingitis]].

#### 5. Laboratory Findings
*   **Hematology:** Acute infections by Pseudomonas strongly stimulate the bone marrow, resulting in marked neutrophilia. 
*   **Definition:** Neutrophilia is defined as an absolute peripheral neutrophil count exceeding 7500/mm³.

> [!warning] Diagram Alert
> Flowchart detailing the progression of Pseudomonas infection in Cystic Fibrosis: from airway colonization -> mucus plugging -> green-colored parenchymal consolidation -> bronchopneumonia

> **Mnemonic for Pseudomonal Infections: PSEUDO**
> **P** - **P**neumonia (Bronchopneumonia & Cystic fibrosis)
> **S** - **S**kin (Furuncles) & **S**alpingitis
> **E** - **E**NT (Otitis media, tonsillitis)
> **U** - **U**nrelenting shock (Waterhouse-Friderichsen syndrome)
> **D** - **D**igestive/Hepatic (Pyogenic liver abscess, appendicitis, cholecystitis)
> **O** - **O**steomyelitis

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
