---
status: pending
tags: []
subject: Dermatology
topic: Superficial Fungal Infections
up: 122
---

# Tinea Pedis

**Definition and Etiology**
Tinea pedis, commonly known as athlete's foot, is a superficial fungal infection affecting the feet. It is a highly prevalent condition caused by dermatophytes, which are keratinophilic fungi. 
*   **Common causative organisms:** *Trichophyton rubrum*, *Trichophyton mentagrophytes* (var. interdigitale), and *Epidermophyton floccosum*. 
*   **Predisposing factors:** Hot and humid climates, prolonged use of occlusive footwear, and [[hyperhidrosis]]. Patients with [[diabetes mellitus]] tend to develop interdigital fungal infections at a younger age.

> [!warning] Diagram Alert
> Illustration showing the different clinical variants of tinea pedis on the foot

### Clinical Variants
Tinea pedis presents in three distinct morphological types:

**1. Interdigital Type (Tinea pedis interdigitalis)**
*   **Most common site:** The fourth toe webspace.
*   **Clinical Features:** Characterized by erythema, desquamation, and white, sodden, macerated skin between the toes. 
*   **Complications:** Fissures between the toes can act as portals of entry for secondary bacterial infections, including pyogenic cocci. It must be differentiated from simple maceration (which does not respond to antifungal therapy) and gram-negative toe web infection.

**2. Vesicular or Inflammatory Type**
*   **Causative organism:** Typically caused by the anthropophilic *Trichophyton mentagrophytes*.
*   **Clinical Features:** Presents with acutely inflammatory multilocular bullae or vesicles, usually involving the thin skin of the plantar arch, sides of the feet, and heel.
*   **Symptoms:** Intense burning and pruritus that accompany the formation of tense vesicles. The vesicles contain tenacious, clear, or straw-colored fluid.

**3. Dry Squamous or Moccasin Type**
*   **Causative organism:** Commonly caused by *Trichophyton rubrum*.
*   **Clinical Features:** Characterized by diffuse branny scaling and erythema covering the soles and extending to the sides of the feet in a moccasin-like distribution. 
*   **Associations:** Frequently coexists with [[onychomycosis]] (fungal infection of the nails) and [[tinea manuum]] (fungal infection of the hand). The presentation of involvement of both feet and one hand is classically known as the "two feet-one hand syndrome".

### Diagnosis

*   **Clinical Examination:** The diagnosis is usually suspected based on the characteristic clinical appearance.
*   **[[KOH Mount|Potassium Hydroxide]] (KOH) Mount:** A simple and rapid bedside test. Copious dry scale from the instep, heel, or sides of the foot is scraped onto a glass slide. For bullae, the roof should be unroofed, and scrapings taken from the underside of the blister roof. A 10-20% potassium hydroxide solution is added, often with 20-40% dimethyl sulfoxide (DMSO) to speed keratin clearance. Under microscopy, the presence of refractile branching hyphae confirms a dermatophyte infection.
*   **Fungal Culture:** Samples can be inoculated on Sabouraud dextrose agar, Mycosel agar, or dermatophyte test medium (DTM). DTM contains a pH indicator that changes color from yellow to red in the presence of alkaline metabolites produced by growing dermatophytes.

### Differential Diagnosis

| Condition | Distinguishing Features |
| :--- | :--- |
| **Candidal intertrigo** | Often presents with satellite pustules and well-defined erythematous, macerated plaques in web spaces. |
| **Gram-negative toe web infection** | Severe maceration, purulent exudate, and lack of response to antifungal therapy; may lead to ulcerative lesions requiring systemic antibiotics. |
| **[[Acute Eczematous Dermatitis\|Contact dermatitis]]** | Shoe dermatitis frequently affects the dorsum of the feet and spares the interdigital spaces. |
| **[[Pompholyx]] (Dyshidrotic eczema)** | Deep-seated vesicles on palms and soles, usually bilateral and highly pruritic, but KOH mount is negative for fungal elements. |
| **Simple Maceration** | Occurs from moisture in closed web spaces, lacks fungal elements on KOH, and does not respond to antifungals. |

### Management and Treatment

**General and Preventive Measures**
*   Patients should be advised to thoroughly dry the toes after bathing.
*   Applying an antiseptic or medicated powder (e.g., tolnaftate) to the feet after bathing helps keep the area dry. Plain talc or cornstarch can be dusted into socks and shoes.
*   Avoid hot, occlusive footwear and use foam or cotton inserts to separate toes at night if significant maceration is present.

**Topical Therapy**
*   Most localized infections respond well to topical antifungal agents.
*   **[[Allylamines]]:** [[Terbinafine]] or butenafine are fungicidal and typically require a shorter course (1 to 2 weeks). 
*   **Azole derivatives:** [[Clotrimazole]], [[miconazole]], econazole, ketoconazole, sulconazole, and oxiconazole. Most require twice-daily application for 2 to 4 weeks.
*   **Adjunctive topical care:** For moist interdigital lesions, 10% aluminum chloride or aluminum acetate soaks can be beneficial. Dilute acetic acid soaks can also be utilized for intertriginous and vesicular types.
*   For the vesicular type, contents of the vesicles can be evacuated by pricking with a sterile needle to relieve discomfort, followed by appropriate topical antifungal therapy.

**Systemic Therapy**
Systemic antifungals are indicated for widespread disease, chronic/recalcitrant infections, or when topical therapy fails.
*   **Terbinafine:** 250 mg/day orally for 1 to 2 weeks is highly effective.
*   **[[Itraconazole]]:** 200 mg twice daily for 1 week.
*   **[[Fluconazole]]:** 150 mg once weekly for 4 weeks.
*   **Griseofulvin:** Ultramicrosize formulation at 500-1000 mg/day for adults (or 10-20 mg/kg/day for children) can be used until clinical and mycological cure is achieved, though newer agents offer much shorter treatment courses.

**Mnemonic for Tinea Pedis Management:**
**DRY FEET**
**D**ry toes thoroughly.
**R**educe moisture with powders.
**Y**ield to topical allylamines (e.g., terbinafine) for rapid results.
**F**luconazole or other systemic agents for severe cases.
**E**valuate for concurrent onychomycosis.
**E**xamine web spaces (especially 4th).
**T**arget secondary bacterial infections if present.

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
