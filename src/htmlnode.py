class HTMLNode:
    """
    Represents a node in an HTML document tree.
    
    Attributes:
        tag (str): The HTML tag (e.g., "p", "div"). None represents plain text.
        value (str): The text content within the tag.
        children (list): A list of child HTMLNode objects.
        props (dict): A dictionary of HTML attributes (e.g., {"href": "url"}).
    """
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        """Override in subclasses to convert the node and children to an HTML string."""
        raise NotImplementedError("to_html method not implemented")

    def props_to_html(self):
        """Converts the props dictionary into a string of HTML attributes."""
        if self.props is None:
            return ""
        props_html = ""
        for key, value in self.props.items():
            props_html += f' {key}="{value}"'
        return props_html

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, children: {self.children}, {self.props})"


class LeafNode(HTMLNode):
    """An HTMLNode that does not have children (e.g., plain text or an <img> tag)."""
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        """Renders the node as an HTML string."""
        if self.tag is None:
            if self.value is None:
                raise ValueError("Invalid HTML: no value")
            return self.value
        
        # Self-closing tags do not require a value or a closing tag
        if self.tag in ["img", "br", "hr", "input", "link", "meta"]:
            return f"<{self.tag}{self.props_to_html()}>"
            
        if self.value is None:
            raise ValueError("Invalid HTML: no value")
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"


class ParentNode(HTMLNode):
    """An HTMLNode that contains other nodes as children."""
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        """Recursively renders the node and all its children as an HTML string."""
        if self.tag is None:
            raise ValueError("Invalid HTML: no tag")
        if self.children is None:
            raise ValueError("Invalid HTML: no children")
        children_html = ""
        for child in self.children:
            children_html += child.to_html()
        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"

    def __repr__(self):
        return f"ParentNode({self.tag}, children: {self.children}, {self.props})"
