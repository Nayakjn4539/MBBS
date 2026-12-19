---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 480
---

# Define Superchlorination

### **Superchlorination**

**Superchlorination** is a powerful method of water purification characterized by the **addition of exceptionally large doses of chlorine** to water, which is obligatorily followed by **dechlorination** (the removal of excess chlorine) after the disinfection process is complete. 

> [!warning] Diagram Alert
> Flowchart illustrating the steps of Superchlorination: Highly Polluted Water -> Addition of large doses of Chlorine -> Contact Time of 20 minutes -> Dechlorination (using Sodium Thiosulphate) -> Safe Potable Water

#### **The Procedure**
1. **Hyper-dosing:** A massive dose of chlorine is added to the water. The chemicals commonly used for this purpose are ***Calcium hypochlorite*** or ***Lithium hypochlorite***.
2. **Contact Time:** The highly chlorinated water is left for a contact period of about **20 minutes**. The high concentration speeds up chemical reactions and ensures the destruction of highly resistant pathogens within this short time frame.
3. **Dechlorination:** The excess free chlorine is neutralized and removed to eliminate the harsh, unpleasant chlorinous taste and odor. 

#### **Common Dechlorinating Agents**
To effectively neutralize the massive chlorine overload, specific chemical agents are added:
*   **Sodium thiosulphate**
*   **Sodium sulphate**

#### **Indications (When is it used?)**
Superchlorination is not for everyday municipal water supply. It is specifically reserved for:
*   **Heavily polluted waters** where the biological and chemical quality fluctuates greatly.
*   Eradication of **highly resistant infectious agents** that survive ordinary chlorination. These include:
    *   Viruses: Polio virus, Infective Hepatitis (Hepatitis A and E) viruses.
    *   Protozoal Cysts: *Entamoeba histolytica*.
    *   Parasites: *Schistosoma* cercariae and *Cyclops* (Guinea worm intermediate host).
*   Maintenance and disinfection of **swimming pools**.
*   Situations demanding **rapid disinfection** with a very short contact time.

#### **Disadvantages**
While highly effective, superchlorination has significant drawbacks if not managed properly:
*   Severe **corrosion of equipment** and metal plumbing.
*   **Bleaching** of hair and clothing.
*   Produces extremely **foul-smelling and harsh-tasting water** if the dechlorination step is skipped or inadequate.

---

### **Mnemonic**
To easily remember the specific **Indications for Superchlorination**, remember the word **SUPER**:
*   **S** - **S**wimming pools
*   **U** - **U**npredictable and fluctuating water quality
*   **P** - **P**olio viruses, Parasites (*Cyclops*), and Protozoal cysts
*   **E** - **E**xtremely polluted water
*   **R** - **R**apid disinfection required 

---

### **Public Health Relevance**
In the field of Community Medicine, superchlorination is a critical emergency intervention tool. During natural disasters, massive floods, or sudden epidemics of water-borne diseases (like Cholera, Hepatitis E, or Polio), local water bodies such as step-wells and ponds become heavily contaminated with fecal matter. Standard chlorination (targeting 0.5 ppm residual chlorine) fails to destroy rugged viral pathogens and cysts. In these dire scenarios, superchlorination followed by dechlorination is the preferred method to swiftly and aggressively halt the chain of transmission, securing the community's drinking water supply.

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
