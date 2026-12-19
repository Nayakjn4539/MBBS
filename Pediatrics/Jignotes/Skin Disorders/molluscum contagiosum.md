---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 537
---

### Molluscum Contagiosum

Molluscum contagiosum is a common and highly contagious viral infection of the skin, predominantly affecting children. 

#### Etiology and Transmission
*   **Pathogen:** The disease is caused by a poxvirus.
*   **Mode of Transmission:** 
    *   **Direct contact:** It spreads rapidly through direct skin-to-skin contact with infected individuals.
    *   **Fomites:** Transmission frequently occurs via contaminated objects such as shared baths, towels, or swimming pools.
    *   **Auto-inoculation:** The virus can easily spread from one part of the body to another through scratching or rubbing.

#### Clinical Features
*   **Lesion Morphology:** The characteristic lesions are multiple, pearly white or pinkish-grey, dome-shaped papules. 
*   **Size:** They typically range from 2 to 5 mm in diameter.
*   **Hallmark Sign:** A central dimple, known as umbilication, is a classic diagnostic feature of the papules.
*   **Distribution:** Lesions can occur on any part of the body. 
*   **Symptoms:** The lesions are usually asymptomatic and non-itchy. However, as they begin to heal and clear, they often develop a surrounding area of erythema and become itchy.

> [!warning] Diagram Alert
> Illustration showing the characteristic pearly, dome-shaped papules with central umbilication typical of molluscum contagiosum

#### Risk Factors and Associations
While it commonly affects healthy children, certain groups are prone to more extensive disease:
*   **[[Atopic dermatitis]]:** Children with [[Acute Eczematous Dermatitis|eczema]] often present with widespread lesions due to impaired skin barrier function.
*   **Immunocompromised state:** Patients with immunodeficiency (e.g., [[HIV  AIDS|HIV infection]]) tend to have numerous, larger, and more persistent lesions.

#### Clinical Course and Complications
*   **Self-limiting nature:** Molluscum contagiosum is generally a self-limiting condition. In individuals with normal immunity, the virus is eventually recognized and cleared by the immune system, leading to spontaneous resolution. This process can take anywhere from a few months up to 18 months to 2 years.
*   **Inflammatory phase:** Healing is sometimes preceded by a brief episode of inflammatory change, where lesions become red and tender before disappearing over a few days.
*   **Secondary Infection:** Because the lesions can become itchy during the clearing phase, scratching can lead to secondary bacterial infection. This may cause spreading erythema and tenderness.

#### Management
*   **Conservative Management:** Since the condition is self-limiting and mostly asymptomatic, reassurance and observation are often sufficient, especially in young children where treatments can be painful.
*   **Infection Prevention:** If lesions are scratched, an antiseptic paint can be applied to prevent secondary bacterial infection.
*   **Active Intervention:** If treatment is desired or necessary (e.g., for cosmetic reasons or to prevent spread), modalities include:
    *   Wart paint
    *   Mechanical extirpation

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
