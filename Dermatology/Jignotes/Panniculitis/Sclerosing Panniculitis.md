---
status: pending
tags: []
subject: Dermatology
topic: Panniculitis
up: 228
---

# Sclerosing Panniculitis

### Sclerosing Panniculitis ([[Lipodermatosclerosis]])

Sclerosing panniculitis, also widely known as lipodermatosclerosis, is a form of panniculitis primarily affecting the subcutaneous fat lobules, strongly associated with underlying venous insufficiency.

#### Clinical Features
*   **Location:** Classically localizes to the lower medial calf. This specific location is highly characteristic and helps differentiate it from other forms of lobular panniculitis and [[erythema nodosum]]. 
*   **Presentation:** Presents as hardened, fibrotic areas that can be extremely painful. 
*   **Overlying Skin Changes:** The dermis frequently exhibits signs of [[stasis dermatitis]], including nodular proliferation of thick-walled blood vessels, hemosiderin deposition, skin atrophy, and significant [[fibrosis]].

> [!warning] Diagram Alert
> Clinical photograph showing the lower leg with an inverted "champagne bottle" appearance, severe erythema, and induration typical of lipodermatosclerosis

#### Histopathology
The microscopic features of sclerosing panniculitis are highly characteristic, though the specific findings vary depending on the evolutionary stage of the lesion. 

| Disease Stage | Key Histopathological Findings |
| :--- | :--- |
| **Early Lesions** | Ischemic necrosis in the center of fat lobules appearing as ghost cells (pale cell walls lacking nuclei). Sparse lymphocytic infiltrate in the fat septa. |
| **Evolving Lesions** | Thickened and fibrosed septa. Mixed inflammatory infiltrate composed of [[lymphocytes]], plasma cells, and [[macrophages]]. Foamy histiocytes encircle areas of fat necrosis. |
| **Hallmark Change** | Presence of fat microcysts lined by feathery, eosinophilic remnants of adipocytes. This distinct feature mimics "frost on a windowpane" and is termed **lipomembranous fat necrosis**. |
| **Late Lesions** | Fat microcysts progressively collapse and are entirely replaced by massive fibrosis. |

> [!warning] Diagram Alert
> Microscopic slide showing lipomembranous fat necrosis with the classic "frost on a windowpane" feathery eosinophilic changes lining the fat microcysts

#### Diagnostic Approach
*   **Clinical Diagnosis:** Diagnosis should primarily be made clinically alongside a careful vascular evaluation for venous insufficiency. 
*   **Biopsy Precautions:** A skin biopsy should generally be **avoided**. Because of the severe localized ischemia and venous stasis, biopsy sites heal very poorly and frequently degenerate into chronic leg ulcers.
*   *If a biopsy is absolutely mandatory*, it must be taken from the most proximal edge of the clinical involvement to minimize healing complications.
*   **Noninvasive Alternatives:** [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] (Magnetic Resonance Imaging) can be successfully utilized to evaluate the tissue and avoid the risk of poorly healing surgical wounds.

#### Management and Treatment
The therapeutic approach to sclerosing panniculitis is notoriously challenging, and established fibrotic areas may be irreversible. 

**1. Physical Modalities (First-Line)**
*   **Compression Therapy:** The absolute mainstay of treatment is the application of graded compression stockings combined with strict leg elevation. 
*   **Advanced Compression:** In severe cases, pressure dressings such as an Unna boot, an Unna boot overlaid with Coban wraps and a foam buttress, or a Profore boot yield dramatic improvement. *Note: Extreme pain may limit a patient's ability to tolerate high-compression dressings initially.*

**2. Pharmacotherapy**
*   **Pentoxifylline:** Dosed at 400–800 mg three times daily. Exceptionally useful for patients failing or initially intolerant to compression dressings.
*   **Hydroxychloroquine:** May be added to pentoxifylline for synergistic improvement.
*   **Fibrinolytic Enhancers:** Stanozolol (2–5 mg twice daily) or oxandrolone (10 mg twice daily) can enhance fibrinolysis and benefit refractory patients. *Caution: Avoid in women of childbearing age due to virilization risks, and monitor for stanozolol-induced hepatitis.*
*   **Local Anti-inflammatories:** Intralesional triamcinolone injections, especially when combined with ultrasound therapy and compression, can help reduce localized inflammation.

**3. Surgical Interventions**
*   Corrective vascular surgery for underlying varicosities and incompetent perforator veins may yield dramatic clinical improvement.

> **Mnemonic for Sclerosing Panniculitis Management: COMPRESS**
> **C**ompression therapy (Unna boot, Profore boot)
> **O**xandrolone (and other anabolics like stanozolol)
> **M**RI (Use instead of biopsy to prevent non-healing ulcers)
> **P**entoxifylline
> **R**aise the leg (Elevation)
> **E**valuate vasculature (Venous insufficiency)
> **S**urgery (For incompetent perforators)
> **S**teroids (Intralesional triamcinolone)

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
