---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 525
---

# Trichuriasis

Trichuriasis is an intestinal infection caused by the nematode [[Trichuris trichiura]], commonly known as the whipworm due to the characteristic shape of the adult worm.

#### Morphology
The parasite exists in different morphological forms that are crucial for understanding its lifecycle and laboratory identification:

**Adult Worms**
*   The adult female is longer (35–50 mm) than the male.
*   The posterior part of the female is shaped like a comma or an arc, which closely resembles the handle of a whip.

**Eggs**
*   **Shape:** Characteristic barrel-shaped (or lemon-shaped) appearance.
*   **Poles:** Possess a distinct mucus plug (bipolar plugs) at both ends of the shell.
*   **Size:** Measure approximately 50–54 µm in length and 22–23 µm in width.
*   **Embryonation:** They are unembryonated when initially passed in feces.
*   **Staining & Physical Properties:** They are bile stained, giving them a yellowish-brown color in a saline mount. The eggs are light enough to float in a saturated salt solution.

> [!warning] Diagram Alert
> Schematic drawing showing the barrel-shaped egg of Trichuris trichiura with characteristic bipolar mucus plugs

#### Clinical Features
While light infections may be asymptomatic, moderate to heavy worm burdens lead to significant gastrointestinal and systemic manifestations:
*   [[Acute Diarrhoeal Diseases|Diarrhea]].
*   Chronic dysentery.
*   Iron-deficiency anemia due to chronic blood loss.
*   [[Rectal prolapse]], a classic complication in severe pediatric cases.

> **Mnemonic for Clinical Features:**
> Remember **DIRT** for heavy *Trichuris* infections:
> **D**ysentery (Chronic)
> **I**ron-deficiency anemia
> **R**ectal prolapse
> **T**richuris trichiura

#### Laboratory Diagnosis
Definitive diagnosis relies on the demonstration of the parasite or its eggs in clinical specimens.

*   **[[Viral Gastroenteritis#Stool Examination|Stool Examination]]:**
    *   Direct wet mount or concentration techniques readily detect the typical barrel-shaped eggs with polar mucus plugs.
    *   Egg output is typically high (approximately 200 eggs per gram of feces per worm pair), making a single fecal smear often sufficient for diagnosing symptomatic cases.
    *   **Preservation:** Formalin is preferred over polyvinyl alcohol for the preservation of stool samples suspected of containing *Trichuris* eggs.
*   **[[Proctoscopy]]:**
    *   Whip-shaped adult worms measuring 3–5 cm long can occasionally be visualized directly on the rectal mucosa.
*   **Blood Findings:**
    *   Peripheral blood eosinophilia is usually present but generally remains moderate (< 15%).
    *   Increased serum IgE level.

#### Treatment 
Treatment involves the use of anti-helminthic medications, primarily benzimidazoles, which show a 70–90% cure rate. 

| Drug Class | Drug Name | Dosage/Regimen |
| :--- | :--- | :--- |
| **Benzimidazoles** | [[Mebendazole]] | 500 mg given as a single dose. |
| | [[Albendazole]] | 400 mg daily for three doses. |
| **Macrocyclic Lactones** | [[Ivermectin]] | 200 mg/kg daily. |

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
