---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 532
---

# Pyodermas

### Classification of Pyodermas

Pyodermas are bacterial infections of the skin. They are broadly classified based on the involvement of the pilosebaceous unit (follicular vs. non-follicular), their tendency to spread (localized vs. spreading), and the depth of skin involvement. 

| Category | Superficial | Deep |
| :--- | :--- | :--- |
| **Follicular** | Superficial folliculitis, Furuncle (boil) | Deep folliculitis, [[Carbuncles\|Carbuncle]] |
| **Non-follicular (Localized)** | [[Impetigo\|Impetigo contagiosa]], Bullous impetigo | [[Ecthyma]] |
| **Non-follicular (Spreading)** | [[Erysipelas]] | [[Cellulitis]] |

### Etiology and Pathogenesis
The vast majority of pyodermas are caused by two primary pathogens:
*   **[[Staphylococcus aureus]]**: Primary causative agent for [[folliculitis]], [[furuncles]], bullous impetigo, and some cases of impetigo contagiosa and ecthyma.
*   **[[Streptococcus pyogenes]]** (Group A beta-hemolytic Streptococcus): Primary causative agent for erysipelas, cellulitis, and some cases of impetigo contagiosa and ecthyma. 

*Predisposing factors* include poor local hygiene, minor trauma, auto-inoculation (scratching), and persistent nasal carriage of *S. aureus* (which often leads to recurrent infections).

> [!warning] Diagram Alert
> Cross-section of the skin showing the depth and anatomical location of various pyodermas (e.g., impetigo in the epidermis, erysipelas involving superficial dermis and lymphatics, cellulitis extending into the deep dermis and subcutaneous fat, and folliculitis centered around the hair follicle).

---

### Clinical Features: Follicular Pyodermas

*   **Folliculitis**: Presents as erythematous follicular papules, frequently surmounted by small pustules. They commonly occur on the face and lower extremities. 
*   **Furuncle**: Also known as a boil. It presents as a firm, red, tender follicular nodule that eventually discharges pus. It heals with minimal scarring and is most commonly found on the buttocks and lower extremities.
*   **Carbuncle**: A deeper, coalesced collection of furuncles with multiple draining sinuses.

---

### Clinical Features: Non-Follicular Localized Pyodermas

*   **Impetigo Contagiosa**:
    *   **Age group:** Mostly seen in children.
    *   **Morphology:** Thin-walled blisters with an erythematous halo that rupture rapidly, leaving characteristic **honey-colored crusts** (golden crusts). 
    *   **Spread:** Spreads rapidly via auto-inoculation (rubbing and scratching) without central clearing.
    *   **Associated signs:** Regional lymphadenopathy is frequent.
    *   **Predilection:** Face (especially around the mouth and nose).
*   **Bullous Impetigo**:
    *   **Age group:** Mostly seen in infants.
    *   **Morphology:** Thick-walled, persistent blisters (bullae) on clinically bland (non-erythematous) skin. They rupture after a few days to leave thin, varnish-like crusts. Lesions often heal in the center to form annular plaques.
    *   **Associated signs:** Lymphadenopathy is rare.
    *   **Predilection:** Face and other parts of the body.
*   **Ecthyma**:
    *   **Age group:** Can occur at any age.
    *   **Morphology:** A deeper form of impetigo presenting as a crusted, tender, erythematous indurated plaque with thick, adherent crusts. Because it extends into the dermis, it heals with scarring.
    *   **Associated signs:** Lymphadenopathy is frequent.
    *   **Predilection:** Thighs and legs.

💡 **Mnemonic for Non-Follicular Localized Pyodermas:** 
**I B**et **E**veryone gets crusted!
**I** = **I**mpetigo contagiosa (Honey crusts, kids)
**B** = **B**ullous impetigo (Thick blisters, infants)
**E** = **E**cthyma (Deep, scarring, any age)

---

### Clinical Features: Non-Follicular Spreading Pyodermas

*   **Erysipelas**:
    *   A superficial, well-demarcated streptococcal infection.
    *   Presents as tender, warm, erythematous, and rapidly spreading plaques.
    *   **Key feature:** Sharply demarcated borders with associated [[edema]] due to the involvement of superficial lymphatic vessels. Superficial vesiculation may occur.
    *   Most common site: Face.
*   **Cellulitis**:
    *   A deeper infection of the skin and subcutaneous tissues.
    *   Presents as a warm, red, painful swelling.
    *   **Key feature:** Poorly defined, indistinct margins.
    *   Associated with marked systemic upset (fever and malaise).
    *   Most common site: Lower extremities.

---

### Complications
1.  **Post-streptococcal glomerulonephritis (PSGN)**: A risk following streptococcal impetigo contagiosa and ecthyma. 
2.  **[[Staphylococcal scalded skin syndrome]] (SSSS)**: A severe complication of bullous impetigo and other localized staphylococcal infections, mediated by the hematogenous spread of epidermolytic exotoxins. It causes widespread blistering and superficial peeling of the skin in thin sheets.
3.  **Local Complications**: Eczematization and permanent scarring (common in deep infections like ecthyma and carbuncle).

---

### Treatment and Management

**General Measures:**
*   Maintain strict local hygiene.
*   Gentle removal of crusts (especially in ecthyma) using warm compresses.
*   Rest and limb elevation (crucial for cellulitis).
*   NSAIDs for the relief of pain and constitutional symptoms (fever).

**Topical Therapy:**
*   Indicated for mild, localized lesions.
*   Agents: [[Mupirocin]], sodium fusidate, or nadifloxacin ointment applied locally.

**Systemic Therapy:**
*   **Indications:** Extensive or spreading lesions (erysipelas, cellulitis), presence of constitutional symptoms (fever, malaise), or significant lymphadenopathy. 
*   **For Staphylococcal (Follicular pyodermas, Bullous impetigo):** Use anti-staphylococcal penicillins (e.g., [[cloxacillin]], flucloxacillin), co-amoxiclav, or macrolides (e.g., [[erythromycin]], [[azithromycin]]).
*   **For Streptococcal (Spreading pyodermas):** Systemic penicillin (oral or intravenous depending on severity). Intravenous antibiotics are necessary for severe cellulitis or erysipelas.
*   **Recurrent Cases:** Often due to persistent nasal carriage of *S. aureus*. Nasal swabbing and eradication with topical mupirocin inside the nares may be required.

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
