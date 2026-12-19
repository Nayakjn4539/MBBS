---
status: pending
tags: []
subject: Pediatrics
topic: Opthalmic Disorders
up: 496
---


# Eye Trauma in Children

## Overview
Eye trauma is a common and important cause of preventable blindness in the pediatric population. Due to active play and curiosity, children are highly susceptible to ocular injuries from sharp objects, chemicals, and firecrackers. Prompt recognition and management are critical to preserve vision and prevent irreversible anatomical damage.

## Etiology and Risk Factors
*   **Accidental Trauma:** 
    *   **Sharp objects:** Knives, [[Instruments used in Laparoscopic Surgery#Scissors|scissors]], needles, bows and arrows, compasses.
    *   **Chemicals:** Edible chuna (calcium hydroxide), cleaning liquids, acids, whitewash paint, Holi colors.
    *   **Sports & Play:** Firecrackers, sports-related injuries, falls.
*   **Birth Trauma:** Usually forceps-related or from prolonged labor, causing tears in Descemet's membrane and subsequent [[corneal edema]].
*   **Non-Accidental Injury (Child Abuse):** Strongly suspected when traumatic retinopathy presents as extensive retinal hemorrhages (e.g., Shaken baby syndrome). 

## Classification of Eye Injuries

### 1. Blunt Trauma
*   May present initially as mild, self-limiting [[anterior uveitis]].
*   Severe blunt trauma can cause massive disruption, leading to:
    *   Hyphema (blood in the anterior chamber).
    *   Lens dislocation or subluxation.
    *   [[Traumatic cataract]] (often rosette or stellate shaped).
    *   [[Retinal detachment]].
    *   Secondary glaucoma (due to angle recession or hyphema).
    *   Globe rupture in extreme cases.

### 2. Penetrating and Perforating Injuries
*   Wounds involving full-thickness disruption of the [[cornea]] or [[sclera]].
*   Major risks include expulsion of intraocular contents, infectious endophthalmitis, and [[sympathetic ophthalmitis]].
*   Requires urgent surgical intervention.

### 3. Chemical Injuries
*   A true ophthalmic emergency where time is of the essence.
*   **Acid burns:** Cause coagulation of surface proteins on the cornea, resulting in rapid scarring but limited deep penetration.
*   **Alkali burns:** (e.g., lime/chuna) Penetrate rapidly into the eye causing widespread liquefactive destruction of intraocular tissues and limbal stem cell deficiency.

> [!warning] Diagram Alert
> Flowchart detailing the immediate triage and management steps for a child presenting with ocular chemical burns versus penetrating eye trauma

## Clinical Evaluation
*   **History:** Determine the exact mechanism, time of injury, and nature of the offending agent. 
*   **Examination:** Assess [[visual acuity]], pupillary reaction, and extraocular motility if the globe is intact.
*   *Caution:* Avoid applying pressure to the globe or forcing the eyelids open if a globe rupture or penetrating injury is suspected, to prevent extrusion of intraocular contents.

## Management Principles

### First Aid and Pre-Hospital Care
*   **General Trauma:** Instruct the child **not to rub the eyes**. 
*   **Dietary Restriction:** Keep the child on oral fluids only or ideally completely fasting (NPO) to avoid delays if general anesthesia is required for emergency surgery.
*   **Chemical Injuries:** **Immediate, copious irrigation** of the injured eye, including the upper conjunctival fornix. Use buffered saline or Ringer's lactate if available, but immediately use clean tap water if no medical fluids are on hand. 

### Hospital Management

| Injury Type | Definitive Management |
| :--- | :--- |
| **Penetrating Injuries** | Urgent surgical repair under general anesthesia. Administer systemic and topical antibiotics. Ensure adequate tetanus prophylaxis. |
| **[[Chemical Injuries]]** | Continued prolonged irrigation. Management of corneal epithelial defects and monitoring for secondary glaucoma. |
| **Blunt Trauma** | Medical management with topical cycloplegics and [[Topical and Systemic Corticosteroids\|corticosteroids]] for [[Anterior Uveitis\|uveitis]]. Surgical intervention if retinal detachment or lens dislocation occurs. |

## Complications of Eye Trauma

*Mnemonic for major complications of penetrating eye trauma: **SECRET***
*   **S** - **Sympathetic ophthalmitis** (inflammatory [[panuveitis]] in the normal, uninjured eye due to auto-sensitization to sequestered uveal antigens).
*   **E** - **Endophthalmitis** (severe intraocular infection).
*   **C** - **[[Cataract]]** (traumatic, resulting in capsular opacification).
*   **R** - **Retinal detachment** or Traumatic retinopathy.
*   **E** - **Expulsion of intraocular contents**.
*   **T** - **[[Tetanus]]** (if prophylaxis is ignored).

Other sequelae include corneal scarring, distorted [[iris]], limbal stem cell deficiency, conjunctival inclusion cyst, and phthisis bulbi (shrunken, non-functional eye).

## Prevention (Preventive Ophthalmology)
*   Educate the community and parents to keep dangerous household objects out of reach.
*   Avoid allowing children to play with sharp toys, firecrackers, or hazardous chemicals (like edible chuna).
*   Promote the use of protective eyewear during sports.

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
