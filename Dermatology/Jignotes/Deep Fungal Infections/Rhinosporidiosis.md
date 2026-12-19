---
status: pending
tags: []
subject: Dermatology
topic: Deep Fungal Infections
up: 135
---

# Rhinosporidiosis

Rhinosporidiosis is a chronic polypoid disease that predominantly involves the mucosal surfaces, most notably the nasal mucosa. It is classified among the deep fungal infections.

#### Clinical Features
*   **Primary Site:** The nasal mucosa is the most commonly affected area.
*   **Other Mucosal Sites:** The disease can also involve the conjunctiva, [[Ophthalmology/Jignotes/Anatomy And Physiology/Lacrimal Apparatus|Lacrimal Apparatus]], oral mucosa, [[urethra]], rectum, [[vagina]], and penis.
*   **Lesion Morphology:**
    *   Early lesions start as small papillomas.
    *   They progressively develop into pedunculated tumors characterized by fissured and warty surfaces.
    *   **Key Clinical Sign:** Grayish white flecks are often visible on the tissue surface. These flecks correspond to the transepithelial elimination of large sporangia.
    *   The lesions are highly vascular and present with **easy bleeding** upon manipulation.
*   **Ocular Involvement:** Conjunctival lesions typically begin as small, pinkish papillary nodules that eventually enlarge, becoming dark and lobulated.
*   **Genital Involvement:** Lesions on the genitalia (such as the penis or vagina) often mimic condylomata or polyps.
*   **Dissemination:** Widespread systemic dissemination and isolated [[Vitamin A#Cutaneous Lesions|cutaneous lesions]] are extremely rare.

> [!warning] Diagram Alert
> clinical photograph or illustration demonstrating a pedunculated, friable nasal polyp with visible grayish-white flecks on the mucosal surface

#### Pathological Highlights
*   The hallmark of Rhinosporidiosis is the presence of large sporangia containing numerous endospores, which are eliminated transepithelially (creating the clinical appearance of the characteristic grayish white flecks).

#### Differential Diagnosis
Because of its polypoid and warty nature, Rhinosporidiosis must be differentiated from several other infectious and granulomatous conditions, particularly when presenting on the face, nose, or genitalia:
*   Rhinoscleroma
*   Syphilitic gumma
*   [[Sarcoidosis]]
*   [[Leishmaniasis]]
*   [[Yaws]] 
*   [[Keloid]]
*   [[Leprosy]] 
*   Hypertrophic tuberculosis
*   [[Genital Warts|Condylomata acuminata]] (specifically for genital lesions)

#### Quick Review: Clinical Presentations by Site

| Site of Infection | Characteristic Presentation |
| :--- | :--- |
| **Nasal mucosa** | Pedunculated tumors, fissured/warty surface, prominent bleeding |
| **Conjunctiva** | Pinkish papillary nodules progressing to dark, lobulated masses |
| **Genitalia** | Polyps or wart-like growths mimicking condylomata |
| **Skin** | Extremely rare; true cutaneous lesions are uncommon |

#### Mnemonic for Rhinosporidiosis Features
Remember the acronym **FLECKS** to recall the key disease characteristics:
*   **F** - Fissured surfaces
*   **L** - Lobulated masses
*   **E** - **E**asy bleeding (highly vascular polyps)
*   **C** - Condyloma-like (in genital variants)
*   **K** - **K**ey site is the nasal mucosa
*   **S** - Sporangia (visible clinically as grayish white flecks)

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
