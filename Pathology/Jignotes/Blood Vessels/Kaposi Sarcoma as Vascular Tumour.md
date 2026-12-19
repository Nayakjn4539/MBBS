---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 387
---

# Kaposi Sarcoma as Vascular Tumour


[[Kaposi sarcoma]] (KS) is an intermediate-grade (borderline or low-grade malignant) vascular tumour caused by human herpesvirus 8 (HHV-8), also known as Kaposi sarcoma-associated herpesvirus (KSHV). It is characterised by the abnormal proliferation of [[Mechanisms maintining Fluidity of Blood|endothelial cells]] and spindle cells of vascular origin. 

### Aetiopathogenesis
*   **Viral Infection:** 95% to 100% of Kaposi sarcoma lesions are infected with human herpesvirus 8 (HHV-8).
*   **Cellular Tropism:** The virus primarily infects endothelial cells and spindle cells, leading to their excessive proliferation. These cells exhibit features of both endothelium and smooth muscle cells.
*   **Host Immunity:** It is an opportunistic neoplasm strongly associated with [[immunosuppression]] (e.g., HIV/AIDS, post-transplant patients).

### Clinical Classification (The Four Epidemiological Forms)

Mnemonic to remember the four forms: **CETA** (Classic, Endemic, Transplant-associated, AIDS-associated).

| Clinical Form | Target Population | Clinical Features & Behaviour | Treatment Approach |
| :--- | :--- | :--- | :--- |
| **Classic (European) KS** | Older men (>60 years) of Mediterranean, Middle Eastern, or Eastern European descent (especially Ashkenazic Jews). Not associated with HIV. | **Indolent course**. Slow-growing, asymptomatic multiple red-purple skin plaques or nodules usually confined to the distal lower extremities. | Local surgical removal. |
| **Endemic (African) KS** | Children and young men in equatorial Africa. | **Aggressive course**. Rapidly involves [[lymph nodes]] and the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]]. High mortality in children. | Chemotherapy / Radiation. |
| **Transplant-associated KS** | Solid organ transplant recipients on long-term immunosuppressive therapy. | **Aggressive course**. Spreads early to visceral organs and skin. | Decrease or modify immunosuppression. |
| **Epidemic (AIDS-associated) KS** | Patients with advanced [[HIV  AIDS\|HIV infection]] and AIDS. | **Highly aggressive course**. Spreads early and widely affects the skin, mucous membranes, lymph nodes, lungs, and gastrointestinal tract. | Antiretroviral therapy (ART) to boost the immune system. |

### Morphological Stages of Kaposi Sarcoma

The development of cutaneous Kaposi sarcoma typically progresses through three distinct sequential stages:

#### 1. Patch Stage
*   **Gross Appearance:** Flat, pink-red to purple macules, typically located on the lower extremities.
*   **Microscopy:** 
    *   Dilated, irregular endothelial-lined spaces in the dermis.
    *   Interspersed [[lymphocytes]] and [[macrophages]].
    *   Presence of extravasated RBCs (red blood cells leaking out of vessels).

#### 2. Plaque Stage
*   **Gross Appearance:** Raised, slightly elevated, larger purplish lesions that spread proximally.
*   **Microscopy:** 
    *   Proliferation of plump spindle cells.
    *   Formation of irregular, jagged, slit-like vascular channels.
    *   Prominent extravasated RBCs and haemosiderin-laden macrophages (due to red blood cell breakdown).

#### 3. Nodular Stage
*   **Gross Appearance:** Distinctly raised, dome-shaped, purple-to-brown tumour nodules. May ulcerate and often accompanied by involvement of lymph nodes and viscera.
*   **Microscopy:** 
    *   Solid sheets of plump, proliferating spindle cells in the dermis and subcutaneous tissue.
    *   Small, scattered slit-like blood vessels interspersed among the spindle cells.
    *   Marked [[haemorrhage]] in the background containing pink droplets, along with lymphocytes and macrophages.

> [!warning] Diagram Alert
> Flowchart demonstrating the histological progression of Kaposi Sarcoma from Patch stage (dilated spaces) to Plaque stage (slit-like channels with spindle cells) to Nodular stage (solid sheets of spindle cells with haemorrhage)

### Important Diagnostic Features
*   **Biopsy:** Essential for definitive diagnosis. The hallmark triad across stages includes spindle cells, slit-like vascular spaces, and extravasated RBCs.
*   **Vascular Markers:** The neoplastic cells will stain positive for endothelial markers (though this is a general principle for vascular tumours, the characteristic morphology coupled with clinical history is usually diagnostic).
*   **Viral Detection:** Detection of HHV-8 latent nuclear antigen within the spindle cells confirms the diagnosis.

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
