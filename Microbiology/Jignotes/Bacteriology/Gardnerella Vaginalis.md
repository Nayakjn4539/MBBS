---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 166
---

# Gardnerella Vaginalis

### **General Characteristics of Gardnerella vaginalis**
*   **Morphology:** It is a pleomorphic, Gram-variable bacillus or coccobacillus. 
*   **Staining Features:** It contains metachromatic granules (similar to *Corynebacterium*, *Yersinia pestis*, etc.) which can be demonstrated using special stains.
*   **Habitat:** Normally present as part of the commensal flora in the human female genital tract.
*   **Intracellular Nature:** Often found adhering to or inside host cells (epithelial cells) in clinical specimens.

### **Pathogenesis and Clinical Features**
Gardnerella vaginalis is the primary causative agent of [[Bacterial vaginosis]] (BV), which is a synergistic polymicrobial infection.
*   **Pathogenesis:** In a healthy vagina, the normal flora is dominated by Lactobacillus species, which maintain an acidic environment (pH < 4.5). In Bacterial vaginosis, the protective lactobacilli are depleted and replaced by an overgrowth of Gardnerella vaginalis along with other anaerobic bacteria (such as Mobiluncus, Bacteroides, and Prevotella).
*   **Clinical Presentation:**
    *   **Vaginal Discharge:** Patients present with a characteristic homogeneous, thin, grayish-white vaginal discharge.
    *   **Odor:** The discharge emits a highly characteristic, offensive fishy odor, which is due to the release of volatile amines (like trimethylamine).
    *   **Lack of Inflammation:** Unlike other genital infections (e.g., Trichomoniasis or Candidiasis), BV typically presents with **no severe itching** or marked mucosal inflammation (hence the term "vaginosis" rather than "vaginitis").

### **Laboratory Diagnosis**

#### **1. Amsel's Criteria (Clinical Diagnosis)**
The diagnosis of Bacterial vaginosis is most commonly made clinically using Amsel's criteria. The presence of **at least 3 out of 4** of the following criteria confirms the diagnosis:

| Criterion | Description |
| :--- | :--- |
| **1. Discharge** | Presence of a thin, homogeneous, milky-white or grayish vaginal discharge. |
| **2. Elevated pH** | Vaginal pH is **> 4.5** (often greater than 5.0). |
| **3. Whiff Test (Amine Test)** | Addition of a drop of 10% [[KOH Mount\|Potassium hydroxide]] (KOH) to the vaginal discharge releases a strong, pungent fishy odor (due to the volatilization of amines). |
| **4. Clue Cells** | Detection of Clue cells on a saline wet mount or Gram stain. |

**Mnemonic for Amsel's Criteria:** **CLUE**
*   **C** - **C**lue cells present
*   **L** - **L**iquid (thin, homogeneous white/gray discharge)
*   **U** - **U**npleasant odor (Positive Whiff test with 10% KOH)
*   **E** - **E**levated pH (> 4.5)

#### **2. Microscopic Examination**
*   **Wet Mount & Gram Stain:** The hallmark finding is the presence of Clue cells. 
*   **What are Clue Cells?** They are vaginal epithelial cells whose margins are completely obscured and stippled by an overwhelming number of attached tiny, Gram-variable coccobacilli (*G. vaginalis*).

> [!warning] Diagram Alert
> Wet mount or Gram stain of vaginal discharge showing a typical Clue Cell—a large, irregular squamous epithelial cell with a granular, "fuzzy" appearance and indistinct borders due to thousands of adhering coccobacilli, contrasted with a normal epithelial cell which has clear, sharp borders.

#### **3. Nugent's Score (Microbiological Diagnosis)**
A standardized, objective scoring system based on the Gram stain of vaginal smears. It quantifies the shift in the vaginal microbiome by assigning a score from 0 to 10.
*   **Scores parameters:** It counts the relative proportions of bacterial morphotypes:
    *   Decrease in Lactobacillus morphotypes (large Gram-positive rods).
    *   Increase in Gardnerella vaginalis and Bacteroides morphotypes (small Gram-variable/Gram-negative rods).
    *   Increase in Mobiluncus morphotypes (curved Gram-variable/Gram-negative rods).
*   **Interpretation:** A Nugent's score of **$\ge$ 7** is definitively diagnostic for Bacterial vaginosis.

#### **4. Culture**
*   Can be isolated on enriched media such as blood agar.
*   **Note:** Routine culture for Gardnerella vaginalis is **not recommended** for diagnosis because it can be cultured from the vagina of many healthy, asymptomatic women.

### **Treatment**
*   **Drug of Choice:** Oral [[Metronidazole]] (typically 500 mg twice daily for 7 days) is highly effective against both *Gardnerella* and the accompanying anaerobic flora.
*   **Alternative Therapy:** Oral [[Clindamycin]] or topical formulations of Metronidazole or Clindamycin can also be used.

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
