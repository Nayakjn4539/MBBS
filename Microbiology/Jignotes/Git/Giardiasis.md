---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 518
---

# Giardiasis

### Etiology and Epidemiology
*   **Causative Agent:** Giardiasis is caused by the intestinal flagellate protozoan **[[Giardia lamblia]]** (also known as *Giardia intestinalis* or *Giardia duodenalis*).
*   **Habitat:** It primarily resides in the [[Parts of GI System|duodenum]] and upper jejunum of the human gastrointestinal tract.
*   **Transmission:** 
    *   Fecal-oral route via ingestion of contaminated water or food.
    *   Person-to-person transmission (common in daycares or institutional settings).
*   **Risk Groups:** Campers, hikers, and travelers. It is a major cause of **Traveler's diarrhea**.

### Morphology of Giardia lamblia
The parasite exists in two distinct morphological stages: the active trophozoite and the dormant cyst.

| Feature | Trophozoite | Cyst |
| :--- | :--- | :--- |
| **Shape** | Pear-shaped / Teardrop | Oval |
| **Size** | 10–20 µm length, 5–15 µm width | 11–14 µm length, 7–10 µm width |
| **Nuclei** | 2 (centrally placed) | 4 (in mature form) |
| **Special Structures** | 2 adhesive disks, 4 pairs of [[flagella]], 1 axoneme | Remnants of axonemes |
| **Motility** | Characteristic "falling leaf" motility | Non-motile |
| **Role in Disease** | Vegetative/Pathogenic stage | Infective/Diagnostic stage |

*Mnemonic:* To remember the appearance of the trophozoite under the microscope, think of an **"Old man with glasses"** (the two nuclei look like eyes/glasses, and the flagella look like hair/beard).

> [!warning] Diagram Alert
> Morphological features showing the internal structures of Giardia lamblia trophozoite (with adhesive disks and flagella) side-by-side with a mature quadrinucleated cyst

### Pathogenesis
1. **Ingestion:** Infection begins with the ingestion of mature, quadrinucleated cysts. 
2. **Excystation:** Gastric acid stimulates excystation in the stomach and duodenum, releasing trophozoites.
3. **Attachment:** Trophozoites attach firmly to the brush border of the intestinal mucosa using their ventral **adhesive disks**.
4. **Mucosal Irritation:** Unlike *[[Entamoeba histolytica]]*, *Giardia lamblia* is strictly luminal and **does not invade tissues**. However, the physical attachment causes mechanical irritation, localized inflammation, and blunting of intestinal villi.
5. **Malabsorption:** The coating of the mucosal surface by massive numbers of trophozoites, combined with villous atrophy, leads to significant **malabsorption** of nutrients, especially fats and fat-soluble vitamins.

### Clinical Features
The incubation period is generally 1 to 2 weeks. The clinical spectrum ranges from asymptomatic carriage to severe, chronic diarrhea.
*   **Asymptomatic Carriage:** Most common presentation. Individuals act as carriers and shed cysts in the feces.
*   **Acute Giardiasis:**
    *   Watery, foul-smelling diarrhea.
    *   Abdominal cramps, bloating, and excessive flatulence.
    *   Nausea and anorexia.
*   **Chronic Giardiasis:**
    *   **[[Bile Salts|Steatorrhea]]**: Passage of frothy, pale, greasy, and extremely offensive-smelling stools containing unabsorbed fat.
    *   Profound weight loss and fatigue.
    *   **[[Malabsorption syndrome]]** (deficiencies in vitamins A, D, E, K, and vitamin B12).

*Mnemonic:* Think of **GIARDIA** for symptoms:
**G** - [[Acute Diarrhoeal Diseases|Gastroenteritis]]
**I** - Intestinal cramps
**A** - Anorexia
**R** - Rotten-smelling stool (Steatorrhea)
**D** - Diarrhea (watery or fatty)
**I** - Itchy skin (hives/urticaria can rarely occur)
**A** - Asymptomatic (in many cases)

### Laboratory Diagnosis
Accurate diagnosis relies on demonstrating the parasite or its antigens in clinical specimens.

#### 1. Stool Microscopy
*   **Direct Wet Mount (Saline):** Used to detect motile trophozoites exhibiting the classic "falling leaf" motility. Best done on fresh, liquid, or diarrheal stool.
*   **Iodine Mount:** Kills trophozoites but provides excellent visualization of the nuclear details and axonemes of the cysts.
*   **Concentration Techniques:** Formalin-ether sedimentation or zinc sulfate flotation is used if the parasitic load is low to concentrate cysts.
*   *Note:* Excretion of cysts can be intermittent, so examination of 3 stool samples collected on alternate days is recommended.

#### 2. Antigen Detection (Copro-antigen)
*   **[[Enzyme-Linked Immunosorbent Assay|ELISA]] and DFA (Direct Fluorescent Antibody):** Highly sensitive and specific tests detecting Giardia antigens in stool. Useful for confirming microscopy-negative samples and during outbreak investigations.
*   **Triage parasite panel:** A rapid immunochromatographic test that can simultaneously detect *Giardia*, *Entamoeba*, and *Cryptosporidium*.

#### 3. Duodenal Sampling
*   **Entero-Test (String Test):** A gelatin capsule attached to a string is swallowed. The capsule dissolves, and the string absorbs duodenal fluid. The string is retrieved and examined for trophozoites.
*   **Duodenal Aspirate/Biopsy:** Performed via endoscopy if stool tests are repeatedly negative but clinical suspicion remains high.

### Treatment
Management focuses on antimicrobial therapy and supportive care (hydration).

*   **First-Line Agents:** 
    *   **[[Metronidazole]]**: Highly effective, standard therapy.
    *   **[[Tinidazole]]**: Often preferred due to a shorter treatment course and single-dose efficacy.
*   **Alternative Agents:**
    *   **[[Nitazoxanide]]**: Very effective, commonly used in pediatric populations.
    *   **[[Paromomycin]]**: An aminoglycoside that is poorly absorbed from the gut; it is considered the drug of choice for pregnant women to avoid potential teratogenic effects of systemic drugs.
*   **Prevention:** Emphasize strict personal hygiene, proper handwashing, and boiling or filtering water when camping or traveling in endemic areas.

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
