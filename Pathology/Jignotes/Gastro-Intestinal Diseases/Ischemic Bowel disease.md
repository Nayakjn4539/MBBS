---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 588
---

### Ischemic Bowel Disease

Ischemic Bowel Disease refers to the structural and functional damage to the intestines caused by an inadequate blood supply. It broadly manifests in two major forms based on the underlying pathogenetic mechanism: **[[Ischemic Bowel disease#Transmural Infarction|Transmural Infarction]]** (due to occlusive causes) and **Haemorrhagic Gastroenteropathy** (due to non-occlusive hypoperfusion). 

#### Etiopathogenesis

The causes of Ischemic Bowel Disease are categorized into occlusive and non-occlusive vascular compromises.

**1. Transmural Infarction (Occlusive Causes)**
This occurs due to a complete mechanical obstruction of the mesenteric blood vessels, leading to infarction of the entire thickness of the bowel wall.
*   **Arterial occlusion:**
    *   [[Atherosclerosis]]
    *   [[Thrombosis]]
    *   [[Embolism]]
    *   [[Polyarteritis nodosa]]
    *   [[Blood Vessels|Aortic aneurysm]]
*   **Venous occlusion:**
    *   Intestinal sepsis (e.g., appendicitis)
    *   Portal venous thrombosis (seen in cirrhosis of the liver)
    *   Tumour invasion
    *   Use of [[oral contraceptives]]
*   **Miscellaneous mechanical causes:**
    *   Strangulated hernia
    *   Torsion (volvulus)
    *   Fibrous bands and adhesions

*Mnemonic for Occlusive Causes of Bowel Infarction:* **VATES**
*   **V**enous thrombosis / Volvulus
*   **A**therosclerosis / Aneurysm
*   **T**hrombosis / Tumour invasion
*   **E**mbolism
*   **S**trangulated hernia / Sepsis

**2. Haemorrhagic Gastroenteropathy (Non-Occlusive Causes)**
This form results from generalized systemic hypoperfusion rather than a physical vascular blockage. It typically spares the deeper muscular and serosal layers.
*   [[Shock]]
*   Cardiac failure
*   Severe infections
*   Intake of vasoconstrictive drugs (e.g., [[digitalis]], [[norepinephrine]])

> [!warning] Diagram Alert
> Flowchart depicting the occlusive and non-occlusive etiologies leading to Transmural Infarction versus Haemorrhagic Gastroenteropathy

#### Morphologic Features

Depending on the depth of the ischemic injury, the gross and microscopic appearances differ significantly.

##### Transmural Infarction
*   **Gross Appearance:**
    *   Produces a **haemorrhagic infarct** (red infarct).
    *   Commonly affects the small bowel or the splenic flexure of the colon (the watershed distribution area of the superior and inferior mesenteric arteries).
    *   The affected bowel segment appears dark purple and markedly congested.
    *   The peritoneal surface is coated with a fibrinous exudate.
    *   The bowel wall is thickened, oedematous, and haemorrhagic.
    *   The lumen is characteristically dilated and filled with [[blood]] and mucus.
    *   *Arterial vs. Venous differentiation:* Arterial occlusion shows a *sharp line of demarcation* between infarcted and normal bowel, whereas venous occlusion shows an infarcted area that *merges imperceptibly* into the normal bowel.
*   **Microscopic Features:**
    *   Extensive coagulative necrosis and ulceration of the [[intestinal mucosa]].
    *   Massive submucosal haemorrhages.
    *   The muscularis propria is initially less severely affected but eventually undergoes necrosis.
    *   Subsequent inflammatory cell infiltration and secondary bacterial infection rapidly lead to [[gangrene]] of the bowel.

##### Haemorrhagic Gastroenteropathy (Non-occlusive)
*   **Gross Appearance:**
    *   Affects a variable length of the bowel.
    *   The segment is red or purple, but crucially, it lacks haemorrhage and exudation on the serosal surface.
    *   The mucosa is oedematous, sloughed, and ulcerated in patches.
    *   The intestinal lumen contains haemorrhagic fluid.
*   **Microscopic Features:**
    *   Patchy ischaemic necrosis limited primarily to the mucosa.
    *   Prominent vascular congestion and scattered haemorrhages with inflammatory cell infiltrate.
    *   Deeper layers such as the muscularis and serosa are *spared*.
    *   Secondary bacterial infection can supervene, resulting in pseudomembranous enterocolitis.

#### Comparison Table: Transmural Infarction vs. Haemorrhagic Gastroenteropathy

| Feature | Transmural Infarction (Occlusive) | Haemorrhagic Gastroenteropathy (Non-occlusive) |
| :--- | :--- | :--- |
| **Pathogenesis** | Mechanical block of mesenteric vessels (Arterial/Venous) | Systemic hypoperfusion / vasoconstriction |
| **Bowel Wall Involvement** | Full-thickness (transmural necrosis) | Superficial (limited to mucosa/submucosa) |
| **Serosal Surface** | Fibrinous exudate and haemorrhage present | Spared; no haemorrhage or exudate |
| **Line of Demarcation** | Sharp (in arterial occlusion) | Patchy and diffuse involvement |
| **Microscopic Hallmark** | Coagulative necrosis, massive submucosal haemorrhages, progression to gangrene | Patchy ischaemic necrosis of mucosa, intact muscularis and serosa |
| **Key Complications** | Bowel perforation, [[peritonitis]], fatal gangrene | Pseudomembranous enterocolitis |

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
