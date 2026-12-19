---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 500
---

### **Collodion Baby**

A collodion baby is a rare presentation in a neonate who is born completely encased in a shiny, taut, lacquer-like membrane known as the collodion membrane. This condition is primarily associated with an underlying genetic disorder of keratinization, most commonly the [[ichthyoses]]. 

> [!warning] Diagram Alert
> Neonate presenting as a collodion baby showing a shiny lacquer-like membrane encasing the body, with features of ectropion, eclabium, and flattened facial features

#### **Clinical Features at Birth**
The presence of the tight collodion membrane leads to several characteristic physical findings due to the mechanical restriction and constriction of the developing fetal tissues:
*   **Skin:** The skin appears shiny and taut, resulting in the obliteration of normal skin markings. 
*   **Face:** 
    *   **Ectropion**: Outward turning of the eyelids.
    *   **Eclabium**: Outward turning of the lips.
    *   **Cartilage flattening**: Flattening of the nose and the ears.
*   **Extremities:** Sausage-shaped swelling of the digits (fingers and toes).

#### **Evolution and Underlying Conditions**
Over the first 1 to 2 weeks of life, the collodion membrane desiccates (dries up) and is gradually shed in large sheets. After shedding, the underlying skin phenotype reveals the definitive diagnosis, which may be:
1.  **[[Ichthyoses#Lamellar Ichthyosis|Lamellar ichthyosis]]**: Often reveals diffuse large, thick, brown plate-like scales with minimal erythema.
2.  **Congenital ichthyosiform erythroderma**: Reveals fine branny scales accompanied by marked erythema.
3.  **X-linked recessive ichthyosis**: May present occasionally as a collodion baby; sheds to reveal large dark brown adherent scales.
4.  **Normal skin**: In a minority of cases, the skin may appear completely normal after the membrane is shed (often termed self-healing collodion baby).

#### **Complications**
Due to the compromised skin barrier, the neonate is at an exceptionally high risk for severe, life-threatening complications:
*   **Thermoinstability**: Inability to regulate body temperature, predisposing the neonate to severe [[hypothermia]] or hyperthermia.
*   **Hypernatremic dehydration**: Due to excessive transepidermal water loss through the defective barrier.
*   **Skin infections**: The fissures and cracks in the shedding membrane provide portals of entry for bacteria.
*   **[[Hospital Infection Control|Sepsis]]**: Systemic spread of cutaneous infections.
*   **[[Pneumonia]]**: Aspiration of squamous material in utero or secondary infections.

#### **Management and Treatment**
These neonates require meticulous, multidisciplinary neonatal intensive care to prevent complications. 

*   **Environment**: Must be managed in a controlled, humidified environment (such as a humidified incubator) to minimize insensible water loss and maintain temperature.
*   **Monitoring**: Careful and continuous monitoring for fluid and electrolyte imbalance, particularly targeting [[hypernatremia]] and dehydration.
*   **Skin care**: Frequent and liberal application of [[emollients]] to keep the membrane soft, facilitate shedding, and enhance the barrier function. 
*   **Eye care**: Paramount importance due to ectropion, which can lead to exposure keratitis or corneal ulceration; requires frequent application of ophthalmic lubricants.
*   **Systemic Therapy**: Oral acitretin (a systemic retinoid) is often needed for severe cases to modulate keratinization and expedite membrane shedding.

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
