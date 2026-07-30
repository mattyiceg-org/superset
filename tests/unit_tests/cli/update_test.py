# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.
from click.testing import CliRunner
from pytest_mock import MockerFixture

from superset.cli.update import set_database_uri


def test_set_database_uri_creates_db_by_default(
    mocker: MockerFixture, app_context: None
) -> None:
    """Without --skip_create the command asks for the database to be created."""
    get_or_create_db = mocker.patch("superset.utils.database.get_or_create_db")

    result = CliRunner().invoke(
        set_database_uri,
        ["--database_name", "examples", "--uri", "sqlite://"],
    )

    assert result.exit_code == 0
    get_or_create_db.assert_called_once_with("examples", "sqlite://", True)


def test_set_database_uri_skip_create(mocker: MockerFixture, app_context: None) -> None:
    """--skip_create is inverted before being passed along."""
    get_or_create_db = mocker.patch("superset.utils.database.get_or_create_db")

    result = CliRunner().invoke(
        set_database_uri,
        ["-d", "examples", "-u", "sqlite://", "-s"],
    )

    assert result.exit_code == 0
    get_or_create_db.assert_called_once_with("examples", "sqlite://", False)
