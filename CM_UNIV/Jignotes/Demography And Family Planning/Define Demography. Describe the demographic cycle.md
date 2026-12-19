---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 252
---

# Define Demography. Describe the demographic cycle

### **Definition of Demography**

**Demography** is defined as the scientific study of human populations. 

It primarily focuses its attention on three readily observable human phenomena:
1. **Changes in population size** (growth or decline)
2. **Composition of the population** (age, sex, etc.)
3. **Distribution of population in space**

Demography deals with **five demographic processes** that are continuously at work and determine the size, composition, and distribution of a population:
*   *Fertility*
*   *Mortality*
*   *Marriage*
*   *Migration*
*   *Social mobility*

---

### **The Demographic Cycle**

The history of world population since 1650 suggests that there is a **demographic cycle of 5 stages** through which every nation passes. 

> [!warning] Diagram Alert
> A line graph of the Demographic Cycle showing 5 stages on the X-axis, with two intersecting curves representing Birth Rate (BR) and Death Rate (DR), and a shaded area between them representing the Demographic Gap and Population Growth

#### **Stages of the Demographic Cycle**

**1. First Stage (High Stationary)**
*   **Characteristics:** Characterized by a _**high birth rate**_ and a _**high death rate**_. 
*   **Population trend:** The high rates cancel each other out, and the population remains **stationary**.
*   **Examples:** India was in this stage until 1920.

**2. Second Stage (Early Expanding)**
*   **Characteristics:** The _**death rate begins to decline**_, while the _**birth rate remains unchanged**_ (high).
*   **Population trend:** The demographic gap starts increasing, resulting in a **rapid/explosive increase** in population.
*   **Examples:** Many countries in South Asia and Africa are currently in this phase.

**3. Third Stage (Late Expanding)**
*   **Characteristics:** The _**death rate declines still further**_, and the _**birth rate tends to fall**_.
*   **Population trend:** The population continues to grow because births still exceed deaths, but the growth rate starts to slow down.
*   **Examples:** **India** has entered this phase. In nations like China and Singapore, birth rates have declined rapidly.

**4. Fourth Stage (Low Stationary)**
*   **Characteristics:** Characterized by a _**low birth rate**_ and a _**low death rate**_.
*   **Population trend:** The population becomes **stationary** again (zero population growth) as the rates balance each other out.
*   **Examples:** Austria, UK, Denmark, Sweden, and Belgium.

**5. Fifth Stage (Declining)**
*   **Characteristics:** The _**birth rate is lower than the death rate**_.
*   **Population trend:** The population actively begins to **decline**.
*   **Examples:** Germany, Hungary, and Japan.

---

### **Summary Table: The Demographic Cycle**

| Stage | Name | Birth Rate | Death Rate | Population Trend | Examples |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **I** | High Stationary | High | High | Stationary | India (till 1920) |
| **II** | Early Expanding | High | Declining | Rapid Growth | South Asia, Africa |
| **III** | Late Expanding | Declining | Declining further | Slower Growth | India, China |
| **IV** | Low Stationary | Low | Low | Stationary | UK, Denmark, Sweden |
| **V** | Declining | Very Low | Low | Decreasing | Germany, Japan, Hungary |

---

### **Mnemonic to Remember the Stages**

To easily remember the 5 stages sequentially: **H**igh stationary, **E**arly expanding, **L**ate expanding, **L**ow stationary, **D**eclining:

💡 **"<u>H</u>uge <u>E</u>lephants <u>L</u>ove <u>L</u>icking <u>D</u>onuts"**
*   **H**uge = **H**igh stationary
*   **E**lephants = **E**arly expanding
*   **L**ove = **L**ate expanding
*   **L**icking = **L**ow stationary
*   **D**onuts = **D**eclining

---

### **Public Health & Clinical Relevance**
*   **Understanding the "Demographic Gap":** The difference between the birth rate and death rate is the demographic gap. This gap is maximum in late Stage II, leading to *population explosion*. By understanding where a country sits in the cycle, public health officials can predict resource needs.
*   **Healthcare Planning:** Countries in Stage II/III (like India) face a massive burden of maternal and child health issues and need strong Family Planning and Immunization programs. Countries in Stage IV/V face a "demographic liability" with an aging population, requiring advanced Geriatric services and chronic disease management.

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
