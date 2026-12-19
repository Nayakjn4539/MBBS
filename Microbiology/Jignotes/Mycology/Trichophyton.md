---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 240
---

# Trichophyton

### **General Characteristics of Trichophyton**
Trichophyton is a highly clinically significant genus of fungi belonging to the group known as dermatophytes. These fungi are capable of invading and utilizing [[Keratinocytes|keratin]] as a nutritional source, leading to superficial fungal infections of the skin, [[hair]], and [[Nail]]. 

### **Comparison of Dermatophyte Genera**
To easily differentiate Trichophyton from the other two dermatophyte genera ([[Microsporum]] and [[Epidermophyton]]), we look at the tissues they infect and their microscopic spore morphology.

*Mnemonic:* **"Trichophyton Takes All, Microsporum Misses Nails, Epidermophyton Evades Hair"**

| Feature | Trichophyton | Microsporum | Epidermophyton |
| :--- | :--- | :--- | :--- |
| **Tissues Infected** | Skin, Hair, Nail | Skin, Hair | Skin, Nail |
| **Microconidia** | Abundant | Rare | Absent |
| **Macroconidia** | Rare (thin-walled, smooth, pencil-shaped) | Numerous (thick-walled, rough, spindle-shaped) | Numerous (smooth-walled, club-shaped) |

### **Morphology and Laboratory Identification**
*   **Specimen Collection**: Skin scrapings from the active margin, plucked hairs (not cut), or nail clippings. 
*   **Direct Microscopy**: Specimens are treated with a 10-20% [[KOH Mount|potassium hydroxide]] (KOH) mount. The KOH digests the keratin, allowing visualization of thin, septate, hyaline hyphae.
    *   *Hair involvement*: Can present as endothrix (spores inside the hair shaft) or ectothrix (spores on the surface of the hair shaft).
*   **Culture**: Organisms are grown on Sabouraud's dextrose agar (SDA) supplemented with cycloheximide and antibiotics to inhibit bacterial growth. Incubation is typically at 25°C - 30°C for up to 4 weeks.
*   **Lactophenol Cotton Blue (LPCB) Mount**: Teased mounts of the culture reveal abundant microconidia and rare, smooth, pencil-shaped macroconidia. Some species possess specialized hyphae (e.g., spiral hyphae, racquet hyphae, or favic chandeliers).

> [!warning] Diagram Alert
> Microscopic morphology showing thin septate hyphae with abundant small microconidia and rare smooth pencil-shaped macroconidia typical of Trichophyton species

### **Clinically Important Trichophyton Species**
*   **Trichophyton rubrum**:
    *   Most common cause of [[dermatophytoses]] globally.
    *   Major cause of [[Tinea corporis]], [[Tinea cruris]], and [[Tinea pedis]].
    *   **Culture**: Produces a characteristic deep red pigment on the reverse side of the Sabouraud's dextrose agar plate.
*   **Trichophyton mentagrophytes**:
    *   Often differentiated from *T. rubrum* by a positive Hair perforation test (wedge-shaped perforations in hair shafts) and a positive [[Biochemical Tests for bacterial Identification#Urease Test|Urease test]]. 
    *   Commonly displays spiral hyphae under the microscope.
*   **Trichophyton tonsurans**:
    *   Most common cause of [[Tinea capitis]] in many regions.
    *   Characteristically causes an endothrix infection (spores replicate inside the hair follicle, causing "black dot" ringworm).
*   **Trichophyton verrucosum**:
    *   A zoophilic species (typically acquired from cattle).
    *   Causes a severe, highly inflammatory, boggy scalp lesion known as a Kerion.
*   **Trichophyton schoenleinii**:
    *   Causes a severe, chronic form of Tinea capitis known as Favus.
    *   Clinically characterized by cup-like crusts on the scalp called scutula.
    *   Microscopically shows characteristic antler-like branching hyphae known as favic chandeliers.
*   **Trichophyton violaceum**:
    *   Causes endothrix hair infections.
    *   Produces characteristic violet-colored colonies on culture media.

### **Clinical Manifestations (Tinea / Ringworm)**
Infections caused by Trichophyton are categorized based on the anatomical site of involvement. These conditions are typically pruritic, scaly, and have an active, advancing erythematous border.
*   **Tinea capitis**: Infection of the scalp and hair. Can range from mild scaling to highly inflammatory Kerion or Favus.
*   **Tinea corporis**: Classic "ringworm" of the non-hairy body trunk and limbs.
*   **Tinea cruris**: Infection of the groin and inner thighs, colloquially known as "jock itch".
*   **Tinea pedis**: Infection of the foot, predominantly the interdigital web spaces, known as "athlete's foot".
*   **[[Tinea manuum]]**: Infection of the palmar aspect of the hands.
*   **[[Onychomycosis|Tinea unguium]] (or Onychomycosis)**: Infection of the nail plate, causing thickened, discolored, and brittle nails.
*   **Tinea barbae**: Infection of the beard and mustache area.
*   **Tinea faciei**: Infection of the non-bearded areas of the face.

### **Treatment**
*   **Topical Antifungals**: First-line therapy for localized skin infections (e.g., Tinea corporis, Tinea pedis, Tinea cruris).
    *   Examples: [[clotrimazole]], [[miconazole]], topical [[terbinafine]], [[tolnaftate]].
*   **Systemic Antifungals**: Required for hair infections (Tinea capitis, Tinea barbae), nail infections (Tinea unguium), or extensive/refractory skin infections.
    *   **terbinafine**: Drug of choice for onychomycosis; highly effective against dermatophytes.
    *   **[[itraconazole]]**: Effective broad-spectrum azole used systemically.
    *   **griseofulvin**: Often used for pediatric Tinea capitis, though it requires a long duration of treatment.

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
