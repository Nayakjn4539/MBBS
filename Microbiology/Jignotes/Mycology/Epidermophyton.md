---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 242
---

# Epidermophyton

### General Characteristics
Epidermophyton is a genus of fungi belonging to the group of dermatophytes, which are responsible for causing superficial fungal infections known as dermatophytosis (or ringworm/tinea). They possess the unique ability to utilize [[Keratinocytes|keratin]] as a source of nutrition, allowing them to infect keratinized tissues. 

*   **Clinically Important Species:** *Epidermophyton floccosum* is the primary pathogen of medical importance in humans. 
*   **Geophilic Species:** *Epidermophyton stockdaleae* (primarily resides in soil).
*   **Habitat:** *E. floccosum* is strictly an **anthropophilic** fungus (exclusively infects humans and is transmitted human-to-human or via fomites).

### Pathogenesis and Clinical Manifestations
Unlike other dermatophytes, *Epidermophyton* specifically targets the **skin** and **nails** but **DOES NOT infect hair**. 

Major clinical conditions include:
1.  **[[Tinea cruris]] (Jock Itch):** Infection of the groin and inner thighs. *E. floccosum* is one of the most common causes.
2.  **[[Tinea pedis]] (Athlete’s Foot):** Infection of the web spaces and soles of the feet.
3.  **[[Tinea corporis]]:** Ringworm infection of the glabrous (non-hairy) skin of the body.
4.  **[[Onychomycosis|Tinea unguium]] (Onychomycosis):** Infection of the nail plates and nail beds.

---

### Morphology 
The microscopic morphological features are the primary diagnostic hallmarks for identifying *Epidermophyton* species.

*   **Hyphae:** Thin, hyaline, and septate.
*   **Macroconidia:** 
    *   **Abundance:** Numerous and easily visible.
    *   **Shape:** **Club-shaped** (spatula or pear-shaped) with blunt ends.
    *   **Wall:** Thick and **smooth-walled**.
    *   **Arrangement:** Found arranged singly or in clusters (often described as resembling bunches of bananas).
    *   **Septation:** Typically multi-septate (containing 2 to 4 cells).
*   **Microconidia:** **Completely absent**. This is the key distinguishing feature from other dermatophytes.

> [!warning] Diagram Alert
> Microscopic appearance of Epidermophyton showing septate hyphae and cluster of smooth, club-shaped macroconidia resembling a bunch of bananas, with a notable absence of microconidia

---

### Cultural Characteristics
*   **Culture Medium:** Readily grows on **Sabouraud's dextrose agar (SDA)** supplemented with cycloheximide (to inhibit saprophytic fungi) and [[chloramphenicol]] (to inhibit bacteria).
*   **Incubation:** Optimum growth occurs at 25°C to 28°C over 1 to 3 weeks.
*   **Macroscopic Colony Appearance:** 
    *   **Surface:** Colonies are initially white and eventually become velvety or powdery.
    *   **Pigmentation:** Characteristic **greenish-yellow** or **khaki** color on the obverse.
    *   **Reverse:** Yellowish-brown pigmentation.

---

### Table: Differentiation of Dermatophyte Genera
| Feature | *Epidermophyton* | *[[Microsporum]]* | *[[Trichophyton]]* |
| :--- | :--- | :--- | :--- |
| **Tissues Infected** | Skin, Nail | Skin, Hair | Skin, Hair, Nail |
| **Macroconidia** | **Numerous**, smooth-walled, **club-shaped** | Numerous, rough/spiny, spindle-shaped | Rare, smooth-walled, pencil-shaped |
| **Microconidia** | **Absent** | Rare | **Abundant** |

---

### Laboratory Diagnosis
1.  **Specimen Collection:**
    *   Skin scrapings from the active, advancing margins of the lesions.
    *   Nail clippings or subungual debris.
    *   *(Note: Hair plucks are useless since it does not infect hair).*
2.  **Direct Microscopy:**
    *   **Potassium hydroxide preparation (10-20% KOH):** Digests keratin and cellular debris. Demonstrates thin, branching, septate hyaline hyphae and arthroconidia. 
    *   **Calcofluor white stain:** Used with a fluorescent microscope to make fungal elements fluoresce brightly.
3.  **Fungal Culture:**
    *   Inoculation on SDA and subsequent microscopic examination of the colonies using a **Lactophenol cotton blue mount (LPCB)** to visualize the characteristic macroconidia.

---

### Treatment
The treatment depends on the site and severity of the infection:
*   **Topical Antifungals:** First-line for localized skin infections (Tinea corporis, Tinea cruris, Tinea pedis). Agents include topical [[Clotrimazole]], [[Miconazole]], or [[Terbinafine]].
*   **Systemic Antifungals:** Required for extensive skin lesions, recalcitrant infections, or nail involvement (Onychomycosis). 
    *   **Oral Terbinafine** or **[[Itraconazole]]** (Drugs of choice for nail infections).
    *   **Oral Griseofulvin** (Alternative, though less commonly used today due to prolonged treatment requirements).

---
### 💡 Mnemonic for Epidermophyton

Think of the word **"CLUB"** to remember its key characteristics:
*   **C** - **C**lub-shaped macroconidia (resemble bananas)
*   **L** - **L**acks microconidia (they are completely absent)
*   **U** - **U**n-able to infect hair (only affects Skin and Nails)
*   **B** - **B**ody, groin, and feet infections (Tinea corporis, Tinea cruris, Tinea pedis)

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
