---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 324
---

### Thermal Burns

Thermal burns are a significant form of tissue injury induced by physical agents (alongside electrical injury, mechanical trauma, and ionizing radiation). They can lead to profound local tissue destruction and devastating systemic consequences, often requiring long-term management for complications related to healing.

> [!warning] Diagram Alert
> Flowchart illustrating the systemic and local pathophysiological consequences of thermal burns, from plasma loss to shock, and skin barrier loss to infection

#### Systemic Pathophysiological Effects
Severe thermal burns affect multiple organ systems beyond the localized skin injury. The immediate threat to life often stems from hemodynamic and hematological derangements. 

*   **Hemodynamic Disorders:**
    *   **[[Hypovolemic shock]]:** Extensive burns lead to a massive loss of plasma from the damaged vascular bed. This severe fluid depletion significantly reduces cardiac output, resulting in life-threatening hypovolemic shock.
    *   **[[Fat embolism]]:** Extensive burns are a documented non-traumatic cause of [[fat embolism syndrome]], where lipid droplets enter the systemic circulation and potentially cause pulmonary or neurological blockages.
*   **Hematological Alterations:** 
    *   **[[Hemolytic Jaundice|Intravascular hemolysis]]:** The direct application of extreme heat to the microvasculature damages circulating red blood cells, leading to acute intravascular hemolysis.
    *   **Red Cell Morphological Changes:** Peripheral blood smear examination in burn patients typically reveals highly abnormal erythrocytes. The thermal damage fragments the red cell membrane, leading to the formation of schistocytes (fragmented red cells or helmet cells) and spherocytes (spherical cells lacking central pallor).

#### Local Complications: Infection and Sepsis
*   **Loss of Mechanical Barrier:** The intact keratinized epidermis normally protects against infection by acting as a physical barrier, maintaining a low pH, and producing antimicrobial fatty acids and defensins.
*   **Vulnerability to Pathogens:** Thermal burns destroy this critical epithelial barrier, rendering the exposed, nutrient-rich wound bed highly susceptible to microbial colonization. This often acts as the entry point for severe, systemic infections and sepsis.

#### Complications of Wound Healing and Repair
Burn survivors frequently suffer from abnormal and excessive tissue repair processes. Long-term morbidity is highly associated with the pathological overgrowth of fibrous tissue.

*   **Hypertrophic scars:** This is a very common complication following burn injuries. It is characterized by the excessive deposition of [[Alveolar-Capillary Membrane|collagen]] within the healing wound bed. These scars occur both at the site of the original burn and at donor graft sites, frequently causing long-term, difficult-to-treat itching.
*   **[[Aberrant healing of Skin Wounds|Keloids]]:** In susceptible individuals (more commonly in individuals with darker skin pigmentation), burns can trigger the formation of keloids. Unlike hypertrophic scars, keloids represent a progressive fibrous overgrowth.
    *   *Morphology:* Grossly, they present as firm, smooth, pink, raised patches with extending claw-like processes (keloid-claw). Microscopically, they consist of thick, homogeneous, eosinophilic hyalinized bands of collagen admixed with thin collagenous fibers and large active [[Scleroderma|fibroblasts]].

#### Summary Table: Pathological Consequences of Thermal Burns

| System / Process | Pathological Consequence | Underlying Mechanism |
| :--- | :--- | :--- |
| **Cardiovascular** | Hypovolemic shock | Massive loss of plasma from denuded tissue surfaces |
| **Hematological** | Hemolysis & Schistocytes | Direct thermal injury to circulating red blood cell membranes |
| **Vascular** | Fat embolism | Non-traumatic release of fat into systemic circulation |
| **Immunological** | Increased Infection Risk | Destruction of the protective keratinized epidermis and defensins |
| **Tissue Repair** | Hypertrophic scars | Excessive collagen deposition localized strictly to the wound bed |
| **Tissue Repair** | Keloids | Progressive overgrowth of hyalinized collagen extending beyond the wound |

#### Mnemonic for Burn Complications
To easily remember the major systemic and local complications of severe thermal burns, use the mnemonic **SHIFT**:
*   **S**hock (Hypovolemic)
*   **H**emolysis (Schistocytes and Spherocytes)
*   **I**nfection (Loss of epidermal barrier)
*   **F**at embolism
*   **T**issue scarring (Hypertrophic scars and Keloids)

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
