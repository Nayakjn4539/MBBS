---
status: pending
tags: []
subject: Dermatology
topic: Deep Fungal Infections
up: 136
---

# Zygomycosis

### Zygomycosis ([[Mucormycosis]])

#### Etiology and Classification
Zygomycosis (also known as phycomycosis) is a broad category of deep fungal infections caused by pathogens in the class Zygomycetes. 
*   The two major orders causing cutaneous infection are Mucorales and Entomophthorales. 
*   Mucormycosis strictly refers to acute, rapidly developing, and often fatal infections caused by the order Mucorales.
*   These fungi are ubiquitous molds commonly found in the soil, on decomposing plant matter, animal matter, and in the air.

| Order | Common Pathogenic Genera |
| :--- | :--- |
| **Mucorales** | *Rhizopus*, *Absidia*, *[[Mucormycosis\|Mucor]]*, *Cunninghamella*, *Apophysomyces*, *Rhizomucor*, *Saksenaea*, *Mortierella*, *Cokeromyces* |

#### Predisposing Factors
While healthy individuals can occasionally develop primary cutaneous disease following trauma, [[burns]], or exposure to contaminated surgical dressings, infections characteristically arise in the setting of severe immunocompromise or metabolic derangement.

*   [[Metabolic Acidosis|Ketoacidosis]] (especially in patients with [[Diabetes Mellitus\|diabetes]])
*   [[Leukemia]] and [[lymphoma]]
*   [[Acquired immunodeficiency syndrome]] ([[AIDS]])
*   Iatrogenic [[immunosuppression]] (e.g., transplant patients)
*   [[Chronic renal failure]]
*   Malnourishment
*   Specific medications: [[methotrexate]], prednisone, and [[infliximab]]

*Mnemonic for Predisposing Factors:* **DEAD KILT**
**D**iabetes (with ketoacidosis)
**E**xtreme malnourishment
**A**IDS
**D**ressings (surgical dressings/burns in healthy hosts)
**K**idney failure (chronic renal failure)
**I**atrogenic immunosuppression (transplant patients)
**L**eukemia/Lymphoma
**T**herapies (methotrexate, prednisone, infliximab)

#### Pathogenesis and Clinical Features
The hallmark of mucormycosis is the pronounced vasculotropism of the organisms. The fungi directly invade the media of muscular vessels, which leads to secondary [[infarction]] of tissue, [[gangrene]], and the formation of black, necrotic, purulent debris. Mortality is extremely high (up to 80% in some series) when the disease is invasive.

**Five Major Clinical Forms:**
1.  Rhinocerebral mucormycosis
2.  Pulmonary mucormycosis
3.  Cutaneous mucormycosis
4.  Gastrointestinal mucormycosis
5.  Disseminated mucormycosis

**Cutaneous Manifestations:**
*   Can occur via direct traumatic implantation or hematogenous dissemination.
*   Presents as ulceration, [[cellulitis]], or necrotic abscesses.
*   Lesions frequently mimic ecthyma gangrenosum due to the vascular occlusion and subsequent [[Tissue Necrosis|necrosis]].

#### Histopathology and Diagnosis
Prompt diagnosis is absolutely essential due to the fulminant nature of the infection. Tissue obtained by skin biopsy or curettage must be examined microscopically and sent for fungal culture.

| Diagnostic Modality | Characteristic Findings |
| :--- | :--- |
| **Histopathology** | Broad, aseptate hyphae with thick, refractile walls.<br>Appear "hollow" in cross-section.<br>Irregular outline with **right-angle branching**. |
| **Staining** | Often stains intensely red with hematoxylin and eosin stain (H&E).<br>Avid staining with tissue Gram stain.<br>Variable staining with standard fungal stains like Gomori methenamine silver (GMS). |

> [!warning] Diagram Alert
> microscopic view showing broad aseptate hyphae branching at right angles and invading a blood vessel

#### Treatment and Management
Management requires an aggressive, multi-pronged approach combining surgical and medical interventions.

*   **Surgical Intervention:** Rapid and extensive surgical debridement or excision of affected necrotic tissue is necessary. For primary cutaneous disease in immunocompetent patients, [[Mohs micrographic surgery]] can be utilized for margin control as a tissue-sparing technique. Very limited disease may sometimes be treated with excision alone, though this is considered risky.
*   **Systemic Antifungal Therapy:**
    *   **First-line:** [[Amphotericin|Liposomal amphotericin B]].
    *   **Alternative/Step-down:** [[Posaconazole]] (400 mg twice daily, administered with meals).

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
