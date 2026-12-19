---
status: pending
tags: []
subject: Dermatology
topic: Papulosquamous Disorders
up: 28
---

# Pityriasis Rubra Pilaris

### Definition and Epidemiology
Pityriasis rubra pilaris (PRP) is an uncommon, chronic, and idiopathic inflammatory papulosquamous disorder. 
*   **Incidence:** Occurs in approximately 1 in 5,000 individuals or less.
*   **Age of Onset:** Demonstrates a bimodal peak in incidence, predominantly affecting patients in their first decade (childhood) and fifth decade (adulthood) of life.
*   **Gender:** Affects males and females equally.

### Clinical Features
The clinical presentation of pityriasis rubra pilaris is highly characteristic, featuring a triad of specific follicular and widespread cutaneous findings.

#### 1. Primary Cutaneous Lesions
*   **Follicular papules:** The earliest and most distinct lesions are acuminate (pointed), erythematous follicular papules that are commonly found on the extensor surfaces and the dorsal aspect of digits. 
*   **Texture:** These papules impart a rough, raspy feel upon palpation, universally described as **"nutmeg grater papules"**.
*   **Cephalocaudal progression:** The erythema and scaling typically begin on the head and neck and slowly progress downward (cephalocaudal spread) across the trunk and extremities.

#### 2. Plaque Formation and Erythroderma
*   The follicular papules tend to group and coalesce into large, yellow-pink or orange-red scaly plaques.
*   **Islands of sparing:** A classic and highly diagnostic hallmark is the presence of sharply demarcated **islands of normal skin** within the expanding erythematous plaques.
*   **[[Erythroderma]]:** The disease frequently progresses to involve >90% of the [[Normal maintenance fluid and electrolyte requirements|body surface area]], leading to generalized exfoliative erythroderma, but these small islands of normal skin characteristically remain visible.

#### 3. Palmoplantar and Facial Involvement
*   **[[Palmoplantar keratoderma]]:** Patients develop a severe, orangish thickening of the palms and soles.
*   **Face and Scalp:** Diffuse erythema and fine scaling of the face are common, accompanied by severe scaling of the scalp (pityriasis capitis).

#### 4. Nail Manifestations
Unlike the nail pitting classically seen in [[psoriasis]], the [[Alopecia Areata#Nail Changes|nail changes]] in pityriasis rubra pilaris include:
*   Hypertrophic nails (thickening of the nail plate).
*   Subungual hyperkeratosis.

> [!warning] Diagram Alert
> A visual progression chart showing cephalocaudal spread starting from the scalp down to the feet, with callouts detailing "nutmeg grater papules" on the knuckles and "orangish keratoderma" on the palms/soles

### Histopathology
A skin biopsy is highly supportive for distinguishing PRP from other papulosquamous disorders (like psoriasis).
*   **Checkerboard pattern:** The most diagnostic feature is alternating horizontal and vertical patterns of orthokeratosis (normal keratinization) and parakeratosis (retention of nuclei in the stratum corneum).

> [!warning] Diagram Alert
> Microscopic view of the epidermis highlighting the alternating "checkerboard" pattern of orthokeratosis and parakeratosis

### Differential Diagnosis
| Feature | Pityriasis Rubra Pilaris (PRP) | Psoriasis |
| :--- | :--- | :--- |
| **Primary Lesion** | Follicular papules (Nutmeg grater) | Erythematous plaques with silvery scales |
| **Spread** | Cephalocaudal progression | Often begins on extensor pressure points |
| **Diagnostic Signs** | Islands of sparing within erythroderma | Positive [[Psoriasis\|Auspitz sign]] (bleeding upon scale removal) |
| **Nails** | Subungual hyperkeratosis, thickening | Pitting, onycholysis, oil drop sign |
| **Histopathology** | Checkerboard pattern (orthokeratosis/parakeratosis) | Regular elongation of rete ridges, Munro microabscesses |

### Treatment and Management
Treatment primarily targets regulating keratinization and reducing inflammation. 
*   **Oral Retinoids:** The treatment of choice for severe or generalized disease is systemic retinoid therapy. **Acitretin** is specifically favored and highly effective.
*   **Topical Therapies:** Emollients, keratolytics, and topical corticosteroids can be used as adjunctive care to manage scaling and soothe erythroderma.

> **Mnemonic for Pityriasis Rubra Pilaris (PRP): "C N O I P"**
> * **C**ephalocaudal spread
> * **N**utmeg grater papules
> * **O**range-red palmoplantar keratoderma
> * **I**slands of normal skin (sparing)
> * **P**arakeratosis & orthokeratosis (Checkerboard pattern)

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
