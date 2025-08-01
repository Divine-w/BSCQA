from app.tool.base import BaseTool, ToolResult


# _BIBSQL_DESCRIPTION = """BibSQL is a query tool designed for bibliographic databases, converting natural language questions into SQL statements to retrieve results. Supported tables include:
#
# book_info: Fields such as book title, author, type, publisher, tags, abstract, rating, ISBN, comments, and publication year.
#
# author_info: Fields like author name, graduation school, achievements, birthday, birthplace, masterpieces, and nationality."""

_BIBSQL_DESCRIPTION = """BibSQL 是一个专为书目数据库设计的查询工具，能够将用户自然语言问题转换为SQL语句，并查询数据库返回结果。支持的数据库表包括：

book_info：包含书名、作者、类型、出版社、标签、摘要、评分、ISBN、评论、出版年份等字段。

author_info：包含作者姓名、毕业院校、成就、生日、出生地、代表作、国籍等字段。"""


class BibSQL(BaseTool):
    name: str = "bibSQL"
    description: str = _BIBSQL_DESCRIPTION
    parameters: dict = {
        "type": "object",
        "properties": {
            "question": {
                "type": "string",
                "description": "(必填）有关书目检索的问题。",
            }
        },
        "required": ["question"],
    }

    async def execute(self, question: str) -> str:
        """Finish the current execution"""
        # return f"No relevant content found in bibliographic database"
        return f"书目数据库中未找到相关内容"
