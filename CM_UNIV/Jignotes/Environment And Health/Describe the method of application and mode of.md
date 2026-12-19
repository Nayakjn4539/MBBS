---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 482
---

# Describe the method of application and mode of

### **Pyrethrum: Origin, Mode of Action, and Method of Application**

Pyrethrum is a naturally occurring, plant-based insecticide of vegetable origin that has been extensively utilized in public health for space spraying and adult insect control. 

#### **1. Origin and Active Principles**
*   **Source:** Extracted from the dried, powdered flower heads of *Chrysanthemum cinerariifolium* (cultivated in Kashmir, Shimla, and the Nilgiris).
*   **Active Ingredients:** The flowers contain volatile oils with complex esters—**Pyrethrins (I and II)** and **Cinerins (I and II)**. 
*   **Properties:** It is highly photodegradable (unstable and easily destroyed by sunlight and heat) and completely harmless to warm-blooded vertebrates.

#### **2. Mode of Action**
*   **Contact Nerve Poison:** Pyrethrum acts primarily as a *contact poison* that directly targets the nervous system of the insect.
*   **Instant Knock-down Effect:** It instantly paralyzes and kills insects (like mosquitoes and flies) on their wings upon mere contact.
*   **Zero Residual Action:** Due to its highly unstable nature when exposed to light and air, it provides only a temporary reduction in insect populations and lacks the long-term residual action seen in synthetic chemicals like DDT. Reinfestation from outside sources can occur within a short time.

#### **3. Method of Application**
Pyrethrum is primarily applied as a **space spray** (mist or fog) to target flying insects in enclosed spaces.

*   **Preparation of Extract:** Traditionally prepared by soaking ½ to 1 lb of dried, powdered chrysanthemum flowers in 1 gallon of kerosene oil for 72 hours to extract the active principles. 
*   **Standard Dosage:** The ready-to-use solution (containing roughly 0.1% pyrethrins) is sprayed at a dosage of **½ to 1 oz per 1,000 cubic feet of space**. Alternatively, a 2.5% pyrethrum solution in kerosene is used for the same volume.
*   **Application Technique:** 
    *   **Equipment:** Requires fine atomization using a hand-held spray gun (for domestic use), power sprayers, ULV (Ultra Low Volume) fogging machines, or pressurized aerosol dispensers (freon gas bombs). 
    *   **Execution:** The spray is dispersed directly into the air of the room.
*   **Post-Spray Protocol:** All doors, windows, and ventilators *must be kept tightly closed for 30 minutes to 1 hour* after application to ensure maximum contact with the flying insects.

#### **4. Synergists and Adjuvants**
To counter its rapid degradation and enhance its killing power, pyrethrum is rarely used alone today. 
*   **Chemical Synergists:** Adding piperonyl butoxide or piperonyl cyclonene (usually in a 1:5 ratio) enhances the action of pyrethrins, making the effect quicker, more persistent, and maximizing the kill rate. 
*   **Economical Adjuvants:** Sesame oil is frequently used as a cheaper synergistic alternative.
*   **Combination Sprays:** A formulation adding 3% DDT is commonly used to synergize the action and provide a standard reference aerosol. 

> [!warning] Diagram Alert
> Flowchart illustrating the extraction of Pyrethrum from Chrysanthemum flowers, its formulation with synergists, and the proper indoor spraying technique

#### **💡 Mnemonic to Remember Pyrethrum Characteristics: "KNOCK"**
*   **K** - **K**erosene is used for extraction
*   **N** - **N**erve poison (Contact action)
*   **O** - **O**ne ounce per 1,000 cubic feet is the dosage
*   **C** - **C**hrysanthemum flowers are the source
*   **K** - **K**nock-down effect is instant (but no residual action)

#### **🏥 Clinical & Public Health Relevance**
*   **Yellow Fever Control:** Pyrethrum aerosol dispensers are standardly used for the mandatory disinsection of aircraft and ships to prevent the international spread of *Aedes aegypti* mosquitoes and Yellow Fever.
*   **Outbreak Management:** Due to its rapid "knock-down" effect, it is highly useful as a temporary emergency measure to bring down adult mosquito populations quickly during explosive outbreaks of vector-borne diseases.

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
