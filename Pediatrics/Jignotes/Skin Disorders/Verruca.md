---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 536
---

# Verruca
[[Human Papilloma Virus|Verruca]] (commonly known as warts) are benign, circumscribed, intra-epidermal lesions caused by the human papilloma virus (HPV). There are more than 100 different types of HPV. 
*   **Transmission:** Occurs via direct personal contact or via fomites. 
*   **Spread:** Lesions often spread locally through autoinoculation or trauma (scratching, shaving).

### **Epidemiology and Clinical Course**
*   **Incidence:** Very common in the pediatric population, with non-genital warts affecting up to 10% of children.
*   **Natural History:** Warts are typically self-limiting. Spontaneous resolution occurs once the host's immune system recognizes and overcomes the virus. Approximately two-thirds of lesions resolve spontaneously within 1 to 2 years.
*   **Risk Factors for Widespread Disease:** Children with compromised skin barriers (such as in [[atopic dermatitis]]) or those who are immunocompromised may present with widespread, recalcitrant lesions.

> [!warning] Diagram Alert
> morphological presentation of different types of warts including common flat plantar and filiform variants

### **Clinical Classification and Features**

Warts are classified based on their morphology and anatomical location.

| Type of Wart | Clinical Features | Sites of Predilection |
| :--- | :--- | :--- |
| ***Verruca vulgaris* (Common warts)** | Single or multiple firm papules with an irregular, hyperkeratotic surface (clefted/cauliflower-like). Start as smooth skin-colored papules and slowly enlarge. | Back of hands, fingers, knees, and any site prone to trauma. |
| ***Verruca plana* (Plane warts)** | Skin-colored, smooth, flat-topped palpable papules. Often exhibit the [[Psoriasis\|Koebner phenomenon]] (linear arrangement of lesions due to autoinoculation from scratching). | Face, dorsum of hands, arms. |
| **Palmoplantar warts** | Become embedded deep into the skin due to pressure/trauma. Divided into two types:<br>1. **Superficial (mosaic):** Painless, hyperkeratotic papules and plaques.<br>2. **Deep (myrmecia):** Painful, deep-seated papules with a surrounding horny collar. | Soles of feet (often painful weight-bearing areas) and less frequently on palms. |
| **Filiform warts** | Thin, elongated, slender stalk-like firm projections arising on a horny base. | Face (especially lips, eyelids, and nostrils). |
| **[[Genital warts]] (*Condyloma acuminata*)** | Fleshy, exophytic, cauliflower-like masses in the anogenital region. | Genital and perianal areas. |

*Clinical Pearl regarding Genital Warts:* While less common in children, their presence requires careful evaluation. In young children (under 4 years), they may result from vertical transmission (in utero or during delivery) or autoinoculation from hand warts of a caregiver. However, in older children, the possibility of sexual abuse must always be strictly evaluated and excluded.

### **Management and Treatment Modalities**
Treatment is aimed at destroying the infected epidermis and stimulating an immune response. Because warts are self-limiting, asymptomatic lesions can often be observed without intervention. When treatment is desired or necessary, multiple modalities exist:

**1. Topical Agents (Keratolytics and Chemicals)**
*   **Salicylic acid paste / Wart paints:** The most common first-line therapy. It is painless, safe, and effective for *Verruca vulgaris* and palmoplantar warts.
*   **Trichloroacetic acid (TCA):** Applied as targeted touches, particularly useful for *Verruca plana*.
*   **Retinoic acid:** Topical application (0.025–0.05%) at night is highly effective for flat warts (*Verruca plana*).
*   **Formalin soaks:** Sometimes utilized for recalcitrant palmoplantar warts.

**2. Physical Extirpation and Destructive Methods**
*   **Cryotherapy:** Application of liquid nitrogen freezes and destroys the infected tissue. While highly effective and accelerating resolution, it is inherently painful and generally *not advised in young children*.
*   **Radio-frequency ablation (RFA):** Highly effective for physically destroying *Verruca vulgaris* and filiform warts under local anesthesia.
*   **Mechanical removal / Curettage:** Used in combination with other destructive modalities.

**Mnemonic to remember the common types of warts:**
**"Very Popular Plantar Features"**
*   **V**erruca vulgaris (Common)
*   **P**lana (Flat/Plane)
*   **P**lantar (and Palmar)
*   **F**iliform (Stalk-like)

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
