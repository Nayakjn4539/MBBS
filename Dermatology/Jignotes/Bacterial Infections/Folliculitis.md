---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 47
---
# Folliculitis

### Definition and Etiology
* **Folliculitis** is a purulent bacterial infection localized to the hair follicle (classified as a follicular pyoderma).
* **Most Common Causative Organism:** [[Staphylococcus aureus]] (coagulase-positive staphylococci).
* **Other Organisms:** [[Pseudomonas aeruginosa]] (associated with hot tub folliculitis), Gram-negative bacteria (e.g., *Proteus*, *Klebsiella*, *E. coli*), and occasionally fungal or viral agents.

### Classification and Clinical Variants
Folliculitis is broadly divided based on the depth of follicular involvement and the specific clinical presentation.

> [!warning] Diagram Alert
> Cross-section of skin comparing superficial folliculitis with pus localized to the follicular ostium versus deep folliculitis involving the deep root, marked perifolliculitis, and abscess formation

#### 1. Superficial Folliculitis
* **Pathology:** Infection is restricted to the upper portion (ostium) of the hair follicle.
* **Morphology:** Presents as a small, dome-shaped pustule situated directly at the mouth of the hair follicle. 
* **Progression:** The pustule ruptures easily and dries to form a small crust. 
* **Hair Growth:** Generally not impaired.
* **Sites of Predilection:** Face, nape of neck, extremities, and buttocks.

#### 2. Deep Folliculitis
* **Pathology:** Infection extends deeply in and around the hair follicle, leading to marked inflammation known as perifolliculitis.
* **Clinical Variants:**
  * **Furuncle (Boil):** A deep-seated, red, painful nodule involving the hair follicle and adjacent contiguous tissue. Tends to suppurate and discharge a necrotic core.
  * **[[Carbuncles|Carbuncle]]:** A deep, necrotizing infection involving a cluster of adjacent hair follicles, often discharging pus through multiple sinuses.
  * **Sycosis barbae (Barber's Itch):** A chronic, perifollicular pustular staphylococcal infection strictly localizing to the beard area.
  * **Stye (Hordeolum):** Deep folliculitis of the eyelash follicle.
  * **Perforating folliculitis of the nose.**

#### 3. Special Etiological Variants
* **Hot Tub Folliculitis:** Caused by Pseudomonas aeruginosa. Strongly associated with bathing in poorly maintained or under-chlorinated spas or hot tubs. Lesions typically concentrate in the "bathing trunk" area.
* **Gram-negative Folliculitis:** Often occurs as a complication of long-term antibiotic therapy (commonly prescribed for [[acne vulgaris]]).

### Predisposing Factors
**Mnemonic:** Remember **"M-E-D-I-C"** to recall the predisposing factors for follicular infections:
* **M**echanical trauma (friction from tight clothing, shaving, plucking)
* **E**nvironmental factors (hot/humid climates causing heavy sweating and maceration)
* **D**iabetes mellitus (especially for recurrent or deep infections)
* **I**mmunosuppression (predisposes to severe, widespread, or persistent disease)
* **C**ontaminated water (Pseudomonas aeruginosa in hot tubs)

*(Note: Mechanical epilation like shaving or waxing can also cause a non-infectious foreign-body reaction known as pseudofolliculitis).*

### Clinical Diagnosis
* Diagnosis is primarily clinical, based on the classic morphology of follicle-oriented pustules and erythematous papules.
* **Laboratory Investigations (for recurrent or refractory cases):**
  * **Gram stain:** Exudate reveals polymorphonuclear leukocytes and Gram-positive cocci in clusters (if *S. aureus*).
  * **Bacterial culture and sensitivity:** Indicated if the patient fails to respond to empiric therapy, or if Methicillin-resistant Staphylococcus aureus ([[Staphylococcal infections|MRSA]]) or Gram-negative organisms are suspected.

### Treatment and Management

#### General Measures
* **Hygiene:** Cleansing and degerming of the skin using antibacterial washes (e.g., chlorhexidine gluconate wash, benzoyl peroxide wash).
* **Bleach baths:** Adding 1/2 cup of bleach to a tub of water helps reduce skin surface staphylococcal carriage in recurrent cases.
* **Compresses:** Application of hot wet soaks using aluminum acetate solution (Burow solution) aids in soothing acute inflammation and promoting drainage.

#### Topical Therapy (For Mild/Superficial Disease)
| Drug Class | Examples | Clinical Notes |
| :--- | :--- | :--- |
| **[[Antimicrobials\|Topical Antibiotics]]** | [[Mupirocin]], [[Fusidic acid]], Retapamulin, Topical clindamycin | Highly effective for localized lesions. Also used intranasally to eradicate carriage. |
| **[[Astringents]]/Drying Agents** | Anhydrous aluminum chloride | Applied once nightly; highly effective for chronic, recalcitrant folliculitis of the buttocks. |

#### Systemic Therapy (For Deep, Extensive, or Refractory Disease)
* **First-line Oral Antibiotics:** Penicillinase-resistant penicillins (e.g., [[Dicloxacillin]], Flucloxacillin) or First-generation cephalosporins (e.g., Cephalexin).
* **If MRSA is Suspected:** Empiric therapy should be shifted to [[Clindamycin]], Trimethoprim-sulfamethoxazole ([[Cotrimoxazole|TMP-SMX]]), [[Doxycycline]], or [[Linezolid]], and ultimately tailored to culture sensitivities.

#### Surgical Management
* Surgical incision and drainage are the treatments of choice for large, fluctuant deep lesions ([[furuncles]] or carbuncles) that have evolved into an abscess.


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
